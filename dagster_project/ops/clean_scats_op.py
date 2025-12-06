from dagster import op
import sys
import os

# Allow Dagster to find your pipeline_code folder
sys.path.append(os.path.abspath("C:/transport_project/pipeline_code"))

from clean_scats import clean_scats  # your existing clean function

@op
def clean_scats_op():
    """Dagster op that cleans SCATS data."""
    print("Running SCATS cleaning through Dagster...")
    clean_scats()
    print("✔ SCATS cleaning completed via Dagster!")
