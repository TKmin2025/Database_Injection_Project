# NoSQL Injection in Healthcare Database Management Systems

## 1. Project Overview

This project evaluates NoSQL injection vulnerabilities in a healthcare database management system using Python and MongoDB.

It demonstrates how malicious input can exploit vulnerable MongoDB queries and evaluates several security mechanisms to reduce the risk of injection attacks.

The project also compares the query performance and scalability of vulnerable and hardened query implementations.

## 2. Technologies Used

- Python 3.13
- MongoDB
- PyMongo
- Pandas
- Git and GitHub
- PyCharm

## 3. Project Structure

```text
Database_Injection_Project/
├── data/
│   └── healthcare_dataset.csv
├── benchmark.py
├── benchmark_results.csv
├── database.py
├── queries.py
├── security.py
├── seed_data.py
├── test.py
├── .gitignore
└── README.md
```

## 4. Security Mechanisms

The project implements and evaluates the following security mechanisms:

### 4.1 Input Validation and Hardened Queries

- Restricts searchable fields using an allow-list.
- Validates input data types.
- Uses explicit `$eq` query operators to prevent user input from being interpreted as MongoDB query operators.

### 4.2 MongoDB Schema Validation

- Implements MongoDB JSON Schema validation.
- Enforces required fields and data types.
- Rejects documents that do not meet the defined schema requirements.

### 4.3 Role-Based Access Control (RBAC) Simulation

- Implements an application-level RBAC simulation using Python dictionaries.
- Allows administrators to access all records.
- Restricts staff access to authorized records.
- Blocks access for unknown users.

## 5. Testing and Evaluation

The project includes tests to evaluate:

- Normal patient search operations.
- NoSQL injection attempts using the `$ne` operator.
- MongoDB schema validation.
- Application-level access control.
- Query execution performance.
- Scalability across different dataset sizes.

The benchmark results are saved in `benchmark_results.csv`.

## 6. How to Run

### Prerequisites

- Python 3.13 or compatible Python version.
- MongoDB installed and running locally.
- Required Python packages.

### Install Dependencies

```bash
pip install pandas pymongo
```

### Run the Project

Execute the following scripts from the project directory:

```bash
python seed_data.py
python test.py
python benchmark.py
```

The seeding script prepares the healthcare dataset in MongoDB. The test script evaluates the security mechanisms, while the benchmark script measures query performance and scalability.

## Execution Evidence

The terminal screenshots are from running `test.py` and `benchmark.py`. The charts were made from those results.

### Functional test

![Functional test](screenshots/01_functional_test.png)

### NoSQL injection test

![NoSQL injection test](screenshots/02_injection_test.png)

### Schema validation test

![Schema validation test](screenshots/03_schema_validation.png)

### Access control test

![Access control test](screenshots/04_access_control.png)

### Query performance, run 1

![Query performance, run 1](screenshots/05_query_performance_run1.png)

### Query performance, run 2

![Query performance, run 2](screenshots/06_query_performance_run2.png)

### Query performance, run 3

![Query performance, run 3](screenshots/07_query_performance_run3.png)

### Scalability, run 1

![Scalability, run 1](screenshots/08_scalability_run1.png)

### Scalability, run 2

![Scalability, run 2](screenshots/09_scalability_run2.png)

### Scalability, run 3

![Scalability, run 3](screenshots/10_scalability_run3.png)

### Chart: records returned for the injection payload

![Chart: records returned for the injection payload](screenshots/11_chart_injection.png)

### Chart: average query time

![Chart: average query time](screenshots/12_chart_query_time.png)

### Chart: scalability

![Chart: scalability](screenshots/13_chart_scalability.png)

The query time and scalability values in the report are the average of the three runs above. `benchmark_results.csv` holds the most recent run (run 3). Timings vary between machines and runs; record counts should stay the same.

## 7. Repository

The source code, benchmark results, and supplementary project materials are available in this public GitHub repository:

https://github.com/TKmin2025/Database_Injection_Project

## 8. Dataset Information

### Dataset Source

The dataset used in this project is the **Healthcare Dataset** created by Prasad Patil and published on Kaggle.

Source: https://www.kaggle.com/datasets/prasad22/healthcare-dataset

According to the dataset description, the data was generated using Python's Faker library to simulate healthcare records for educational, research, and data analysis purposes. It is entirely synthetic and does not contain real patient information.

### Dataset Characteristics

- Original records: 55,500
- Original attributes: 15
- Duplicate records removed: 534
- Final records used: 54,966

### Dataset Attributes

The original dataset contains 15 attributes:

1. Name
2. Age
3. Gender
4. Blood Type
5. Medical Condition
6. Date of Admission
7. Doctor
8. Hospital
9. Insurance Provider
10. Billing Amount
11. Room Number
12. Admission Type
13. Discharge Date
14. Medication
15. Test Results

### Dataset Usage in This Project

The dataset is used to populate the MongoDB healthcare database and evaluate NoSQL injection vulnerabilities and security mechanisms.

It provides synthetic healthcare records for testing query operations, input validation, MongoDB schema validation, application-level access control, query performance, and scalability.

### Acknowledgement

The dataset was created by Prasad Patil using Python's Faker library. The original dataset description states that it contains synthetic data and no real patient information.