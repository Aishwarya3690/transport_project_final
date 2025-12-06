from dagster import op
import sys
import os

# Add pipeline_code path
sys.path.append(os.path.abspath("C:/transport_project/pipeline_code"))

# Import your loader function
from load_tripupdates_postgres import load_tripupdates_to_postgres

@op
def load_tripupdates_postgres_op():
    print("🔄 Loading Trip Updates cleaned data into PostgreSQL...")

    # Explicit path check to avoid Dagster using wrong working directory
    path = r"C:\transport_project\data_clean\trip_updates_clean.csv"

    if not os.path.exists(path):
        raise FileNotFoundError(f"❌ File not found at: {path}")

    if os.path.getsize(path) == 0:
        raise ValueError(f"❌ File exists but is empty: {path}")

    load_tripupdates_to_postgres()
    print("✔ Trip Updates cleaned data loaded into PostgreSQL!")
