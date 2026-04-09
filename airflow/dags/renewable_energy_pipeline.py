from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator

PROJECT_DIR = "/opt/project"
DBT_DIR = f"{PROJECT_DIR}/dbt_renewable_energy_analytics"

default_args = {
    "owner": "airflow",
}

with DAG(
    dag_id="renewable_energy_pipeline",
    default_args=default_args,
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["renewable", "energy", "weather"],
) as dag:

    ingest_opsd = BashOperator(
        task_id="ingest_opsd",
        bash_command=f"cd {PROJECT_DIR} && python -m ingestion.opsd",
    )

    ingest_dwd_wind = BashOperator(
        task_id="ingest_dwd_wind",
        bash_command=f"cd {PROJECT_DIR} && python -m ingestion.dwd_wind",
    )

    ingest_dwd_solar = BashOperator(
        task_id="ingest_dwd_solar",
        bash_command=f"cd {PROJECT_DIR} && python -m ingestion.dwd_solar",
    )

    ingest_dwd_air_temperature = BashOperator(
        task_id="ingest_dwd_air_temperature",
        bash_command=f"cd {PROJECT_DIR} && python -m ingestion.dwd_air_temperature",
    )

    ingest_dwd_cloudiness = BashOperator(
        task_id="ingest_dwd_cloudiness",
        bash_command=f"cd {PROJECT_DIR} && python -m ingestion.dwd_cloudiness",
    )

    ingest_dwd_station_metadata = BashOperator(
        task_id="ingest_dwd_station_metadata",
        bash_command=f"cd {PROJECT_DIR} && python -m ingestion.dwd_station_metadata",
    )

    build_station_metadata_seed = BashOperator(
        task_id="build_station_metadata_seed",
        bash_command=f"cd {PROJECT_DIR} && python -m pipeline.build_station_metadata_seed",
    )

    upload_to_gcs = BashOperator(
        task_id="upload_to_gcs",
        bash_command=f"cd {PROJECT_DIR} && python -m pipeline.upload_to_gcs",
    )

    load_to_bigquery = BashOperator(
        task_id="load_to_bigquery",
        bash_command=f"cd {PROJECT_DIR} && python -m pipeline.load_to_bigquery",
    )

    dbt_seed = BashOperator(
        task_id="dbt_seed",
        bash_command=(
            f"cd {DBT_DIR} && "
            "dbt seed --project-dir . "
            "--profiles-dir ./profiles "
            "--full-refresh"
        ),
    )

    dbt_run = BashOperator(
        task_id="dbt_run",
        bash_command=(
            f"cd {DBT_DIR} && "
            "dbt run --project-dir . "
            "--profiles-dir ./profiles"
        ),
    )

    dbt_test = BashOperator(
        task_id="dbt_test",
        bash_command=(
            f"cd {DBT_DIR} && "
            "dbt test --project-dir . "
            "--profiles-dir ./profiles"
        ),
    )

    [
        ingest_opsd,
        ingest_dwd_wind,
        ingest_dwd_solar,
        ingest_dwd_air_temperature,
        ingest_dwd_cloudiness,
        ingest_dwd_station_metadata,
    ] >> build_station_metadata_seed >> upload_to_gcs >> load_to_bigquery >> dbt_seed >> dbt_run >> dbt_test