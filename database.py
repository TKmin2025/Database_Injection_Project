from pymongo import MongoClient

# MongoDB configuration
MONGO_URI = "mongodb://localhost:27017/"

DATABASE_NAME = "healthcare_db"
COLLECTION_NAME = "patients"

# MongoDB client
_mongo_client = None
def get_mongo_collection():
    global _mongo_client
    if _mongo_client is None:
        _mongo_client = MongoClient(MONGO_URI)
    db = _mongo_client[DATABASE_NAME]
    return db[COLLECTION_NAME]


def close_mongo_clients():
    global _mongo_client
    if _mongo_client is not None:
        _mongo_client.close()
        _mongo_client = None

