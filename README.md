# Databricks Airflow Integration

This repository demonstrates how to orchestrate a [Databricks job](https://docs.databricks.com/aws/en/jobs/how-to/use-airflow-with-jobs) using Apache Airflow locally.

This project is separated into multiple steps.

## Project Setup

See the instructions in the `airflow_install.md` file to install and configure an Airflow environment and start the Airflow webserver and scheduler locally.

## DAGs

The `dags/` folder contains the DAGs that will be picked up by the Airflow scheduler and displayed in the UI.

### Databricks Test DAG

The DAG `databricks_test_dag.py` defines a very basic pipeline to trigger an existing Databricks job.

- **Operator**: We use the `DatabricksRunNowOperator` from the `apache-airflow-providers-databricks` library, which allows us to trigger an existing job in a Databricks workspace.
- **Connection**: It relies on an Airflow connection called `databricks_default` that must be configured in the Airflow UI with your Databricks Workspace URL and a Personal Access Token (PAT).
- **Job ID**: The job triggered is currently hardcoded to `job_id='182492712802174'`.

When the DAG execution is launched, the `run_now` task calls the Databricks API to run the specific job and waits for its completion.

### First Experiment: Running the DAG

Here is a look at the first experiment running this basic pipeline:

1. **Airflow Web UI - Task View**  
   The `databricks_test_dag` and its tasks can be monitored directly from the Airflow Web UI.
   ![Airflow Task](img/airflow_screen1.png)

2. **Airflow Web UI - DAG Graph**  
   The DAG structure contains only one task, `run_now`, which triggers the Databricks job.
   ![Airflow DAG](img/airflow_screen2_dag.png)

3. **Databricks UI - Job Run**  
   Once triggered by Airflow, the job run appears in the Databricks workspace and executes the underlying task.
   ![Databricks Job](img/databricks_screen1_job.png)
