from dagster import job

from ops.ingest_scats_op import ingest_scats_op
from ops.tripupdates_ingest_op import ingest_tripupdates_op
from ops.clean_scats_op import clean_scats_op
from ops.clean_tripupdates_op import clean_tripupdates_op
from ops.load_scats_postgres_op import load_scats_postgres_op
from ops.load_tripupdates_postgres_op import load_tripupdates_postgres_op

@job
def full_pipeline_job():
    # Ingest
    ingest_scats_op()
    ingest_tripupdates_op()

    # Clean
    clean_scats_op()
    clean_tripupdates_op()

    # Load
    load_scats_postgres_op()
    load_tripupdates_postgres_op()
