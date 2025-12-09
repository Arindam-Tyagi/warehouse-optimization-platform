import os
from pymongo import MongoClient

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017/warehouse_db")

client = MongoClient(MONGO_URL)
db = client["warehouse_db"]
