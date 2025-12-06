import pandas as pd
from pymongo import MongoClient # type: ignore

def clean_tripupdates():

    # Connect to MongoDB
    client = MongoClient("mongodb://localhost:27017/")
    db = client["traffic_raw"]
    collection = db["trip_updates_raw"]

    # Load data
    data = list(collection.find({}, {"_id": 0}))

    rows = []

    for item in data:
        entity = item.get("entity", [])
        for e in entity:
            trip = e.get("trip_update", {})

            trip_info = trip.get("trip", {})
            stop_time_updates = trip.get("stop_time_update", [])

            for stop in stop_time_updates:
                row = {
                    "trip_id": trip_info.get("trip_id"),
                    "route_id": trip_info.get("route_id"),
                    "start_date": trip_info.get("start_date"),
                    "start_time": trip_info.get("start_time"),
                    "stop_id": stop.get("stop_id"),
                    "stop_sequence": stop.get("stop_sequence"),
                    "arrival_time": stop.get("arrival", {}).get("time"),
                    "departure_time": stop.get("departure", {}).get("time"),
                    "delay": stop.get("arrival", {}).get("delay")
                }
                rows.append(row)

    # Convert to DataFrame
    df = pd.DataFrame(rows)

    # Clean types
    df["stop_sequence"] = pd.to_numeric(df["stop_sequence"], errors="coerce")
    df["delay"] = pd.to_numeric(df["delay"], errors="coerce")

    # Remove rows with no trip ID
    df = df.dropna(subset=["trip_id"])

    # Convert UNIX timestamps to datetime
    df["arrival_time"] = pd.to_datetime(df["arrival_time"], unit="s", errors="coerce")
    df["departure_time"] = pd.to_datetime(df["departure_time"], unit="s", errors="coerce")

    print("✔ Trip Updates cleaned successfully!")
    print(df.head())

    # Save cleaned CSV (optional)
    df.to_csv(r"C:\transport_project\data_clean\trip_updates_clean.csv", index=False)

    return df


if __name__ == "__main__":
    clean_tripupdates()
