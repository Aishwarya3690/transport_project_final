import pandas as pd
from pymongo import MongoClient

def clean_scats():
    # 1. Connect to MongoDB
    client = MongoClient("mongodb://localhost:27017/")
    db = client["traffic_raw"]
    collection = db["scats_raw"]

    # 2. Load data from MongoDB
    data = list(collection.find({}, {"_id": 0}))  # remove _id for cleaning
    df = pd.DataFrame(data)

    # -----------------------
    # 3. CLEANING STEPS
    # -----------------------

    # Convert date/time columns (update the column name if different)
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # Convert numeric columns (detect automatically)
    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = pd.to_numeric(df[col], errors="ignore")

    # Remove rows with missing date
    if "Date" in df.columns:
        df = df.dropna(subset=["Date"])

    # Remove duplicates
    df = df.drop_duplicates()

    # Drop rows with all NaN values
    df = df.dropna(how="all")

    # -----------------------
    # 4. SAVE CLEAN DATA LOCALLY
    # -----------------------
    df.to_csv("../data_clean/scats_clean.csv", index=False)

    print("✔ SCATS data cleaned and saved to data_clean/scats_clean.csv")
    return df

if __name__ == "__main__":
    clean_scats()
