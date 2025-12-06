from dagster import op
import sys, os

# Add your pipeline_code folder
sys.path.append(os.path.abspath("C:/transport_project/pipeline_code"))

from load_tripupdates_postgres import load_tripupdates_to_postgres

@op
def load_tripupdates_op():
    """Load cleaned Trip Updates data into PostgreSQL."""
    print("▶ Running TripUpdates LOAD via Dagster...")
    load_tripupdates_to_postgres()
    print("✔ TripUpdates loaded into PostgreSQL!")
