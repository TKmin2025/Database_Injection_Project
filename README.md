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

## 7. Repository

The source code, benchmark results, and supplementary project materials are available in this public GitHub repository:

https://github.com/TKmin2025/Database_Injection_Project

## 8. Dataset Information

### Dataset Source

The healthcare dataset used in this project is a synthetic dataset generated using the Python Faker library. It was designed to imitate the structure and attributes of real-world healthcare records for educational, research, and data analysis purposes.

**Dataset characteristics:**
- Contains synthetic healthcare records.
- Does not contain real patient information.
- Includes patient demographics, medical conditions, admission details, insurance information, billing amounts, medications, and test results.
- Suitable for database testing, data analysis, and machine learning experiments.

### Main Dataset Attributes

The original dataset contains the following attributes:

| Attribute | Description |
|---|---|
| Name | Patient name |
| Age | Patient age |
| Gender | Patient gender |
| Blood Type | Patient blood type |
| Medical Condition | Primary medical condition |
| Date of Admission | Patient admission date |
| Doctor | Responsible doctor |
| Hospital | Healthcare facility |
| Insurance Provider | Patient's insurance provider |
| Billing Amount | Healthcare service billing amount |
| Room Number | Patient room number |
| Admission Type | Type of admission |
| Discharge Date | Patient discharge date |
| Medication | Prescribed or administered medication |
| Test Results | Medical test results |

### Dataset Usage in This Project

The dataset is used to populate the MongoDB healthcare database and evaluate NoSQL injection vulnerabilities and security mechanisms.

It provides synthetic healthcare records for testing query operations, input validation, schema validation, access control, and query performance.

### Acknowledgement

The dataset creator acknowledges the use of Python's Faker library to generate synthetic healthcare data and emphasizes that the dataset contains no real patient information.

**Dataset Source:** [Healthcare Dataset – Kaggle](https://www.kaggle.com/datasets/prasad22/healthcare-dataset)

