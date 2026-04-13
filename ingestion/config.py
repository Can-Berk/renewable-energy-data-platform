from pathlib import Path
import os

PROJECT_START = "2015-01-01T00:00:00Z"
PROJECT_END = "2020-10-01T00:00:00Z"

STATION_IDS = ["03631", "03987", "02290"]

DATA_DIR = Path("data")
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"

OPSD_URL = (
    "https://data.open-power-system-data.org/time_series/2020-10-06/"
    "time_series_60min_singleindex.csv"
)

DWD_BASE_URL = (
    "https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly"
)

GCP_PROJECT_ID = os.environ["GCP_PROJECT_ID"]
GCS_BUCKET = os.environ["GCS_BUCKET"]
BQ_DATASET = os.environ["BQ_DATASET"]
GCP_REGION = os.getenv("GCP_REGION", "europe-west3")