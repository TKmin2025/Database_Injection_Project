import time
import pandas as pd
import statistics

from database import get_mongo_collection, close_mongo_clients


# Benchmark Configuration
CSV_PATH = "data/healthcare_dataset.csv"

SEARCH_FIELD = "medical_condition"
SEARCH_VALUE = "Diabetes"

WARMUP_RUNS = 10
TEST_RUNS = 50

DATA_SIZES = [1000, 10000, 30000]


# 1. Load Healthcare Dataset
def load_benchmark_data():
    df = pd.read_csv(CSV_PATH)

    # Remove duplicate records
    df = df.drop_duplicates()

    # Standardize column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Convert date fields
    for column in ["date_of_admission", "discharge_date"]:
        df[column] = pd.to_datetime(
            df[column],
            errors="raise"
        )

    # Generate record IDs
    df.insert(0, "record_id", range(1, len(df) + 1))

    return df.to_dict(orient="records")


# 2. Vulnerable Query
def benchmark_vulnerable(collection, field, value):
    return list(collection.find({
        field: value
    }))


# 3. Hardened Query
def benchmark_hardened(collection, field, value):
    allowed_fields = {
        "name",
        "medical_condition",
        "blood_type",
        "hospital",
        "doctor"
    }

    if not isinstance(field, str) or field not in allowed_fields:
        raise ValueError("Invalid search field.")

    if not isinstance(value, str):
        raise ValueError("Search value must be a string.")

    return list(collection.find({
        field: {"$eq": value}
    }))


# 4. Measure Query Execution Time
def measure_both_queries(collection):
    query_functions = [
        ("Vulnerable", benchmark_vulnerable),
        ("Hardened", benchmark_hardened)
    ]

    execution_times = {
        "Vulnerable": [],
        "Hardened": []
    }

    records_found = {}

    # Warm-up
    for _ in range(WARMUP_RUNS):
        for name, query_function in query_functions:
            query_function(
                collection,
                SEARCH_FIELD,
                SEARCH_VALUE
            )

    # Actual measurement
    for i in range(TEST_RUNS):
        # Alternate execution order
        current_order = (
            query_functions if i % 2 == 0
            else list(reversed(query_functions))
        )

        for name, query_function in current_order:
            start_time = time.perf_counter()

            result = query_function(
                collection,
                SEARCH_FIELD,
                SEARCH_VALUE
            )

            end_time = time.perf_counter()

            execution_times[name].append(
                end_time - start_time
            )

            records_found[name] = len(result)

    results = {}

    for name in ["Vulnerable", "Hardened"]:
        times = execution_times[name]

        results[name] = {
            "average_time": statistics.mean(times),
            "minimum_time": min(times),
            "maximum_time": max(times),
            "std_deviation": statistics.stdev(times),
            "records_found": records_found[name]
        }

    return results


# 5. Run Query Performance Test
def run_query_performance(collection):
    print("\n========== Query Performance Test ==========")
    print(f"Dataset Size: {collection.count_documents({})}")

    results = []

    query_results = measure_both_queries(collection)

    for name in ["Vulnerable", "Hardened"]:
        result = query_results[name]

        results.append({
            "Experiment": "Query Performance",
            "Dataset Size": collection.count_documents({}),
            "Query Type": name,
            "Average Time (seconds)": result["average_time"],
            "Minimum Time (seconds)": result["minimum_time"],
            "Maximum Time (seconds)": result["maximum_time"],
            "Standard Deviation": result["std_deviation"],
            "Records Found": result["records_found"]
        })

        print(f"\n{name} Query:")
        print(f"Average: {result['average_time']:.6f} seconds")
        print(f"Minimum: {result['minimum_time']:.6f} seconds")
        print(f"Maximum: {result['maximum_time']:.6f} seconds")
        print(f"Standard Deviation: {result['std_deviation']:.6f}")
        print(f"Records Found: {result['records_found']}")

    return results


# 6. Run Scalability Test
def run_scalability_test(collection, records):
    print("\n========== Scalability Test ==========")

    results = []

    # Include the full dataset size
    data_sizes = sorted(set(DATA_SIZES + [len(records)]))

    for size in data_sizes:
        print(f"\nTesting {size} records...")

        # Clear only the temporary benchmark collection
        collection.delete_many({})

        selected_records = records[:size]

        # Insert data in batches
        batch_size = 1000

        for i in range(0, len(selected_records), batch_size):
            batch = selected_records[i:i + batch_size]

            if batch:
                collection.insert_many(batch)

        print(f"Records inserted: {collection.count_documents({})}")

        # Test both query types
        query_results = measure_both_queries(collection)

        for name in ["Vulnerable", "Hardened"]:
            result = query_results[name]
            results.append({
                "Experiment": "Scalability",
                "Dataset Size": size,
                "Query Type": name,
                "Average Time (seconds)": result["average_time"],
                "Minimum Time (seconds)": result["minimum_time"],
                "Maximum Time (seconds)": result["maximum_time"],
                "Standard Deviation": result["std_deviation"],
                "Records Found": result["records_found"]
            })

            print(
                f"{name}: "
                f"{result['average_time']:.6f} seconds"
            )

    return results


# 7. Main
def main():
    benchmark_collection = None
    try:
        print("Loading Healthcare Dataset...")
        records = load_benchmark_data()

        print(f"Total records: {len(records)}")

        database_collection = get_mongo_collection()

        # Create a separate temporary collection
        benchmark_collection = (
            database_collection.database["benchmark_patients"]
        )

        # Remove previous benchmark data
        benchmark_collection.drop()

        # Insert the complete dataset
        batch_size = 1000

        for i in range(0, len(records), batch_size):
            batch = records[i:i + batch_size]

            if batch:
                benchmark_collection.insert_many(batch)

        # Experiment 1: Query Performance
        performance_results = run_query_performance(
            benchmark_collection
        )

        # Experiment 2: Scalability
        scalability_results = run_scalability_test(
            benchmark_collection,
            records
        )

        # Combine and export results
        all_results = performance_results + scalability_results

        results_df = pd.DataFrame(all_results)

        results_df.to_csv(
            "benchmark_results.csv",
            index=False
        )

        print("\n========== Benchmark Completed ==========")
        print("Results saved to benchmark_results.csv")

    finally:
        # Remove temporary benchmark collection
        if benchmark_collection is not None:
            benchmark_collection.drop()

        close_mongo_clients()

if __name__ == "__main__":
    main()
