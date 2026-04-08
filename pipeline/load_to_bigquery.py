from pathlib import Path

from google.cloud import bigquery

from ingestion.config import BQ_DATASET, GCP_PROJECT_ID

PROCESSED_DIR = Path("data/processed")

TABLE_FILE_MAP = {
    "opsd_germany": PROCESSED_DIR / "opsd_germany.csv",
    "dwd_wind": PROCESSED_DIR / "dwd_wind.csv",
    "dwd_solar": PROCESSED_DIR / "dwd_solar.csv",
    "dwd_air_temperature": PROCESSED_DIR / "dwd_air_temperature.csv",
    "dwd_cloudiness": PROCESSED_DIR / "dwd_cloudiness.csv",
}


TABLE_SCHEMAS = {
    "opsd_germany": [
        bigquery.SchemaField("timestamp", "TIMESTAMP"),
        bigquery.SchemaField("load", "FLOAT"),
        bigquery.SchemaField("wind_generation", "FLOAT"),
        bigquery.SchemaField("solar_generation", "FLOAT"),
    ],
    "dwd_wind": [
        bigquery.SchemaField("timestamp", "TIMESTAMP"),
        bigquery.SchemaField("station_id", "STRING"),
        bigquery.SchemaField("wind_speed", "FLOAT"),
    ],
    "dwd_solar": [
        bigquery.SchemaField("timestamp", "TIMESTAMP"),
        bigquery.SchemaField("station_id", "STRING"),
        bigquery.SchemaField("solar_radiation", "FLOAT"),
    ],
    "dwd_air_temperature": [
        bigquery.SchemaField("timestamp", "TIMESTAMP"),
        bigquery.SchemaField("station_id", "STRING"),
        bigquery.SchemaField("temperature", "FLOAT"),
    ],
    "dwd_cloudiness": [
        bigquery.SchemaField("timestamp", "TIMESTAMP"),
        bigquery.SchemaField("station_id", "STRING"),
        bigquery.SchemaField("cloudiness", "FLOAT"),
    ],
}


def load_csv_to_bq(client: bigquery.Client, table_name: str, file_path: Path) -> None:
    table_id = f"{GCP_PROJECT_ID}.{BQ_DATASET}.{table_name}"

    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1,
        schema=TABLE_SCHEMAS[table_name],    # autodetect=True causes BigQuery to infer station_id as INTEGER.
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
    )

    with file_path.open("rb") as f:
        job = client.load_table_from_file(f, table_id, job_config=job_config)

    job.result()

    table = client.get_table(table_id)
    print(f"Loaded {table.num_rows} rows into {table_id}")


def main() -> None:
    client = bigquery.Client(project=GCP_PROJECT_ID)

    for table_name, file_path in TABLE_FILE_MAP.items():
        if not file_path.exists():
            raise FileNotFoundError(f"Missing file: {file_path}")
        load_csv_to_bq(client, table_name, file_path)


if __name__ == "__main__":
    main()