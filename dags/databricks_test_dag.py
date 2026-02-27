from airflow import DAG
from airflow.providers.databricks.operators.databricks import DatabricksRunNowOperator
from datetime import datetime, timedelta
import pendulum

local_tz = pendulum.timezone("UTC")

with DAG(
    dag_id='databricks_dag',
    start_date=datetime.now(tz=local_tz) - timedelta(days=2),
    schedule=None,  # <-- use 'schedule' instead of 'schedule_interval'
    catchup=False,
    tags=['example']
) as dag:

    run_job = DatabricksRunNowOperator(
        task_id='run_now',
        databricks_conn_id='databricks_default',
        job_id='182492712802174'
    )