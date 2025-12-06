import pandas as pd
from sqlalchemy import create_engine

def load_tripupdates_to_postgres():

    # Load cleaned CSV
    df = pd.read_csv(r"C:\transport_project\data_clean\trip_updates_clean.csv")

    # FIX: Replace with your REAL encoded password
    engine = create_engine(
        "postgresql://postgres:Aishu%4011@localhost:5432/transport_project"
    )

    # Load into PostgreSQL
    df.to_sql("tripupdates_clean", engine, if_exists="replace", index=False)

    print("✔ Trip Updates cleaned data loaded into PostgreSQL!")


if __name__ == "__main__":
    load_tripupdates_to_postgres()
