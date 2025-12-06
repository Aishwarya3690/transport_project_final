from dagster import job
from ops.load_scats_op import load_scats_op
from ops.load_tripupdates_op import load_tripupdates_op

@job
def load_cleaned_job():
    load_scats_op()
    load_tripupdates_op()
