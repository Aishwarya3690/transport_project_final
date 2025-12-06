from dagster import Definitions

# Import jobs
from jobs.ingestion_job import ingest_raw_job
from jobs.cleaning_job import cleaning_job
from jobs.load_job import load_cleaned_job
from jobs.full_pipeline_job import full_pipeline_job

defs = Definitions(
    jobs=[
        ingest_raw_job,
        cleaning_job,
        load_cleaned_job,
        full_pipeline_job
    ],
)




