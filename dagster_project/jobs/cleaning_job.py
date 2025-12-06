from dagster import job
from ops.clean_scats_op import clean_scats_op
from ops.clean_tripupdates_op import clean_tripupdates_op

@job
def cleaning_job():
    clean_scats_op()
    clean_tripupdates_op()
