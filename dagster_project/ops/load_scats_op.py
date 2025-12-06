from dagster import op
import sys, os

# Add your pipeline_code folder
sys.path.append(os.path.abspath("C:/transport_project/pipeline_code"))

from load_scats_postgres import load_scats_to_postgres

@op
def load_scats_op():
    """Load cleaned SCATS data into PostgreSQL."""
    print("▶ Running SCATS LOAD via Dagster...")
    load_scats_to_postgres()
    print("✔ SCATS loaded into PostgreSQL!")
