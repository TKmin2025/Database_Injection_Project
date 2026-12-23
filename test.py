from queries import patient_search_vulnerable,patient_search_hardened
from security import enable_schema_validation,get_authorized_records
from database import get_mongo_collection, close_mongo_clients
from pymongo.errors import WriteError


# 1. Normal Patient Search Test
def test_normal_search():
    print("\n========== Normal Patient Search Test ==========")

    search_field = "medical_condition"
    search_value = "Diabetes"

    print("\nMongoDB Vulnerable:")
    vulnerable_result = patient_search_vulnerable(
        search_field,
        search_value
    )
    print("Records found:", len(vulnerable_result))

    print("\nMongoDB Hardened:")
    hardened_result = patient_search_hardened(
        search_field,
        search_value
    )
    print("Records found:", len(hardened_result))


# 2. NoSQL Injection Test
def test_injection():
    print("\n========== NoSQL Injection Test ==========")

    malicious_input = {"$ne": None}

    print("\n========== Vulnerable Query ==========")

    try:
        vulnerable_result = patient_search_vulnerable(
            "medical_condition",
            malicious_input
        )

        print("Attack executed.")
        print("Records returned:", len(vulnerable_result))

    except (TypeError, ValueError) as e:
        print("Error:", e)

    print("\n========== Hardened Query ==========")

    try:
        hardened_result = patient_search_hardened(
            "medical_condition",
            malicious_input
        )

        print("Records returned:", len(hardened_result))

    except ValueError as e:
        print("Attack blocked:", e)


# 3. Schema Validation Test
def test_schema_validation():
    print("\n========== Schema Validation Test ==========")

    collection = get_mongo_collection()

    try:
        enable_schema_validation()

        # Test 1: Valid document
        valid_document = {
            "record_id": 999999,
            "name": "Test Patient",
            "age": 30,
            "medical_condition": "Diabetes",
            "blood_type": "A+"
        }

        try:
            collection.insert_one(valid_document)
            print("\nValid Document: Accepted")

        except WriteError as e:
            print("\nValid Document: Rejected")
            print(e)

        # Test 2: Invalid document
        invalid_document = {
            "record_id": 999998,
            "name": "Test Patient",
            "age": "thirty",
            "medical_condition": "Diabetes",
            "blood_type": "A+"
        }

        try:
            collection.insert_one(invalid_document)
            print("\nInvalid Document: Accepted (Unexpected)")

        except WriteError:
            print("\nInvalid Document: Rejected (Expected)")

    finally:
        collection.delete_many({
            "record_id": {"$in": [999999, 999998]}
        })


# 4. Access Control Test
def test_access_control():
    print("\n========== Access Control Test ==========")

    # Test 1: Admin
    try:
        admin_records = get_authorized_records("admin")
        print("\nAdmin Records:", len(admin_records))

    except PermissionError as e:
        print("Admin Access Denied:", e)

    # Test 2: Staff
    try:
        staff_records = get_authorized_records("staff_001")
        print("\nStaff Records:", len(staff_records))

    except PermissionError as e:
        print("Staff Access Denied:", e)

    # Test 3: Unauthorized User
    try:
        unknown_records = get_authorized_records("unknown")
        print("\nUnauthorized Records:", len(unknown_records))

    except PermissionError as e:
        print("\nUnauthorized User Blocked:", e)


# Main
def main():
    try:
        test_normal_search()
        test_injection()
        test_schema_validation()
        test_access_control()

    finally:
        close_mongo_clients()


if __name__ == "__main__":
    main()


