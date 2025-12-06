import pandas as pd
from pymongo import MongoClient

def ingest_scats():
    # 1. Connect to MongoDB
    client = MongoClient("mongodb://localhost:27017/")
    db = client["traffic_raw"]
    collection = db["scats_raw"]

    # 2. Read the CSV file
    df = pd.read_csv("../data_raw/scats.csv")

    # 3. Convert dataframe to dictionary format
    records = df.to_dict(orient="records")

    # 4. Insert into MongoDB
    collection.insert_many(records)

    print("✔ SCATS data inserted into MongoDB successfully!")

if __name__ == "__main__":
    ingest_scats()
