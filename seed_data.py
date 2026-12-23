import pandas as pd

from database import (get_mongo_collection,close_mongo_clients)

CSV_PATH = "data/healthcare_dataset.csv"

def load_healthcare_data():
    df = pd.read_csv(CSV_PATH)

    # Remove completely duplicated records
    original_count = len(df)
    df = df.drop_duplicates()
    duplicate_count = original_count - len(df)

    # Convert column names to lowercase snake_case
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Generate a unique record ID
    df.insert(
        0,
        "record_id",
        range(1, len(df) + 1)
    )

    # Convert date fields
    date_columns = [
        "date_of_admission",
        "discharge_date"
    ]

    for column in date_columns:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

        df[column] = pd.to_datetime(
            df[column],
            errors="raise"
        )

    records = df.to_dict(orient="records")

    print("Healthcare Dataset Loaded")
    print("-------------------------")
    print(f"Original records: {original_count}")
    print(f"Duplicate records removed: {duplicate_count}")
    print(f"Records to import: {len(records)}")

    return records


def seed_mongodb(collection, records):
    batch_size = 1000
    for i in range(0, len(records), batch_size):
        batch = records[i:i + batch_size]
        if batch:
            collection.insert_many(batch)
    print("Inserted successfully!")


def run_seeder():
    try:
        records = load_healthcare_data()
        collection = get_mongo_collection(
        )

        # Clear existing test data
        collection.delete_many({})

        # Import healthcare records
        seed_mongodb(collection, records)

        print("\n==============================")
        print(f"Total imported: {len(records)}")
        print("Healthcare database is ready.")

    finally:
        close_mongo_clients()

if __name__ == "__main__":
    run_seeder()






