from database import get_mongo_collection

# 1. Vulnerable Patient Search
def patient_search_vulnerable(field, value):
    col = get_mongo_collection()
    return list(col.find({
        field: value
    }))


# 2. Hardened Patient Search
def patient_search_hardened(field, value):
    allowed_fields = {
        "name",
        "medical_condition",
        "blood_type",
        "hospital",
        "doctor"
    }

    # Layer 1: Input Validation
    if not isinstance(field, str) or field not in allowed_fields:
        raise ValueError("Invalid search field.")
    if not isinstance(value, str):
        raise ValueError("Search value must be a string.")

    # Layer 2: Safe Query Construction
    col = get_mongo_collection()
    return list(col.find({
        field: {"$eq": value}
    }))
