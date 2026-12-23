from database import get_mongo_collection

def enable_schema_validation():
    db = get_mongo_collection().database

    validator = {
        "$jsonSchema": {
            "bsonType": "object",
            "required": [
                "record_id",
                "name",
                "age",
                "medical_condition",
                "blood_type"
            ],
            "properties": {
                "record_id": {
                    "bsonType": "int"
                },
                "name": {
                    "bsonType": "string"
                },
                "age": {
                    "bsonType": ["int", "double"]
                },
                "medical_condition": {
                    "bsonType": "string"
                },
                "blood_type": {
                    "bsonType": "string"
                }
            }
        }
    }

    db.command({
        "collMod": "patients",
        "validator": validator,
        "validationLevel": "strict",
        "validationAction": "error"
    })

    print("MongoDB Schema Validation enabled.")


# Role-Based Access Control (RBAC)
# Demo users and their permissions
USERS = {
    "admin": {
        "role": "admin"
    },
    "staff_001": {
        "role": "staff",
        "allowed_record_ids": [1, 2, 3, 4, 5]
    }
}

def get_authorized_records(username):
    # Check whether the user exists
    if username not in USERS:
        raise PermissionError("User does not exist.")

    user = USERS[username]
    collection = get_mongo_collection()

    # Admin can access all records
    if user["role"] == "admin":
        return list(collection.find())

    # Staff can only access assigned records
    if user["role"] == "staff":
        allowed_ids = user["allowed_record_ids"]

        return list(
            collection.find({
                "record_id": {"$in": allowed_ids}
            })
        )

    raise PermissionError("Access denied.")
