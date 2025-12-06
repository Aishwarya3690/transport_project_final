import pandas as pd
from sqlalchemy import create_engine
from postgres_connection import get_postgres_engine

def load_scats_to_postgres():
    engine = create_engine(
    "postgresql://postgres:Aishu%4011@localhost:5432/transport_project"
)


    # Load cleaned file
    df = pd.read_csv("../data_clean/scats_clean.csv")

    # Write to PostgreSQL
    df.to_sql("scats_clean", engine, if_exists="replace", index=False)

    print("✔ SCATS cleaned data loaded into PostgreSQL!")

if __name__ == "__main__":
    load_scats_to_postgres()
