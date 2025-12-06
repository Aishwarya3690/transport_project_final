import pandas as pd
from postgres_connection import get_postgres_engine

def load_trip_updates_to_postgres():
    engine = get_postgres_engine()

    df = pd.read_csv("../data_clean/trip_updates_clean.csv")

    df.to_sql("trip_updates_clean", engine, if_exists="replace", index=False)

    print("✔ Trip Updates cleaned data loaded into PostgreSQL!")

if __name__ == "__main__":
    load_trip_updates_to_postgres()
