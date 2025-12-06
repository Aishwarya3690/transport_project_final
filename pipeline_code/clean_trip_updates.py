import json
import pandas as pd
from pymongo import MongoClient

def clean_trip_updates():
    # 1. Connect to MongoDB
    client = MongoClient("mongodb://localhost:27017/")
    db = client["bus_raw"]
    collection = db["trip_updates_raw"]

    # 2. Load raw JSON (GTFS-RT)
    raw_data = list(collection.find({}, {"_id": 0}))

    # If JSON was stored as a list or dictionary
    if isinstance(raw_data, list):
        data = raw_data[0] if len(raw_data) > 0 else {}
    else:
        data = raw_data

    # GTFS TripUpdates are inside the "entity" list
    trip_list = data.get("entity", [])

    cleaned_rows = []

    for trip in trip_list:
        # Make sure it's a trip_update entry
        if "trip_update" not in trip:
            continue

        t = trip["trip_update"]

        # Extract trip_info (may be missing)
        trip_info = t.get("trip", {})
        stop_time_updates = t.get("stop_time_update", [])

        for stop in stop_time_updates:
            cleaned_rows.append({
                "trip_id": trip_info.get("trip_id"),
                "route_id": trip_info.get("route_id"),
                "start_time": trip_info.get("start_time"),
                "start_date": trip_info.get("start_date"),

                "stop_sequence": stop.get("stop_sequence"),
                "stop_id": stop.get("stop_id"),

                "arrival_delay": stop.get("arrival", {}).get("delay"),
                "departure_delay": stop.get("departure", {}).get("delay"),

                "timestamp": t.get("timestamp")
            })

    # Convert to DataFrame
    df = pd.DataFrame(cleaned_rows)

    # -----------------------
    # 3. CLEANING STEPS
    # -----------------------

    # Convert timestamps
    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"], unit="s", errors="coerce")

    # Convert start_date
    if "start_date" in df.columns:
        df["start_date"] = pd.to_datetime(df["start_date"], format="%Y%m%d", errors="ignore")

    # Convert numeric fields
    numeric_cols = ["stop_sequence", "arrival_delay", "departure_delay"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Remove rows missing trip_id
    df = df.dropna(subset=["trip_id"])

    # Remove duplicates
    df = df.drop_duplicates()

    # -----------------------
    # 4. SAVE CLEAN DATA LOCALLY
    # -----------------------
    df.to_csv("../data_clean/trip_updates_clean.csv", index=False)

    print("✔ Trip Updates cleaned and saved to data_clean/trip_updates_clean.csv")
    return df


if __name__ == "__main__":
    clean_trip_updates()
