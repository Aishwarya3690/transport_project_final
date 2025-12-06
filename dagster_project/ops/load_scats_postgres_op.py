from dagster import op
import sys, os

# Add your pipeline_code folder so Python can find the script
sys.path.append(os.path.abspath("C:/transport_project/pipeline_code"))

from load_scats_postgres import load_scats_to_postgres

@op
def load_scats_postgres_op():
    print("Running SCATS load into PostgreSQL through Dagster...")
    load_scats_to_postgres()
    print("✔ SCATS data loaded to PostgreSQL via Dagster!")
