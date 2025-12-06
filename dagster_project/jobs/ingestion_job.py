from dagster import job
from ops.ingest_scats_op import ingest_scats_op
from ops.tripupdates_ingest_op import ingest_tripupdates_op

@job
def ingest_raw_job():
    """Job to ingest BOTH raw datasets into MongoDB."""
    ingest_scats_op()
    ingest_tripupdates_op()
