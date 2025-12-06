from dagster import op
import sys
import os
import pandas as pd
from pymongo import MongoClient

# allow Dagster to find pipeline_code
sys.path.append(os.path.abspath("C:/transport_project/pipeline_code"))

@op
def clean_tripupdates_op():
    """Read RAW trip updates from MongoDB, clean it, and write CLEANED data back to MongoDB."""
    
    # 1️⃣ CONNECT TO MONGODB
    client = MongoClient("mongodb://localhost:27017/")
    db = client["transport_db"]

    raw_collection = db["tripupdates_raw"]
    clean_collection = db["tripupdates_clean"]

    print("Fetching raw trip updates from MongoDB...")
    raw_data = list(raw_collection.find())

    if len(raw_data) == 0:
        raise Exception("❌ No raw trip updates found in MongoDB!")

    df = pd.DataFrame(raw_data)

    # 2️⃣ CLEANING LOGIC
    # Drop MongoDB internal ID
    if "_id" in df.columns:
        df = df.drop(columns=["_id"])

    # Convert timestamps
    df["arrival_time"] = pd.to_datetime(df["arrival_time"], unit="s", errors="coerce")
    df["departure_time"] = pd.to_datetime(df["departure_time"], unit="s", errors="coerce")

    # Handle missing delay
    df["delay"] = pd.to_numeric(df["delay"], errors="coerce").fillna(0)

    print("✔ Trip Updates cleaned successfully!")
    print(df.head())

    # 3️⃣ STORE CLEANED DATA BACK TO MONGO
    clean_collection.delete_many({})  # clear old records
    clean_collection.insert_many(df.to_dict("records"))

    print("✔ Clean trip updates saved to MongoDB (tripupdates_clean collection)")
