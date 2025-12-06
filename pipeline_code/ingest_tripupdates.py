import json
from pymongo import MongoClient  # type: ignore

def ingest_tripupdates():
    # Connect to MongoDB
    client = MongoClient("mongodb://localhost:27017/")
    
    # ✅ USE ONE CONSISTENT DATABASE
    db = client["transport_db"]     
    collection = db["trip_updates_raw"]

    # Load local JSON file
    file_path = r"C:\transport_project\data_raw\trip_updates.json"

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Insert into MongoDB
    if isinstance(data, list):
        collection.insert_many(data)
    else:
        collection.insert_one(data)

    print("✔ Trip Updates raw data inserted into MongoDB (transport_db.trip_updates_raw) successfully!")

if __name__ == "__main__":
    ingest_tripupdates()
