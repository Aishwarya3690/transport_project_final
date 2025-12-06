from dagster import op
import sys
import os

# Ensure Python can find your pipeline_code directory
sys.path.append(os.path.abspath("C:/transport_project/pipeline_code"))

from ingest_scats import ingest_scats  # your existing function

@op
def ingest_scats_op():
    """Dagster op that runs your existing SCATS ingestion script."""
    print("Running SCATS ingestion through Dagster...")
    ingest_scats()
    print("✔ SCATS ingestion completed via Dagster!")
