from dagster import op
import sys
import os

# Allow Dagster to find your pipeline_code folder
sys.path.append(os.path.abspath("C:/transport_project/pipeline_code"))

# Import your existing ingestion function from pipeline_code
from ingest_tripupdates import ingest_tripupdates


@op
def ingest_tripupdates_op():
    """Dagster op that runs your existing Trip Updates ingestion script."""
    print("🚀 Running Trip Updates ingestion through Dagster...")
    ingest_tripupdates()   # <-- your real ingestion function
    print("✔ Trip Updates ingestion completed via Dagster!")

