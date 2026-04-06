from pathlib import Path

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

GCP_PROJECT_ID = "renewable-energy-platform-a1"
GCS_BUCKET = "renewable-energy-platform-a1-bucket"
BQ_DATASET = "energy_weather"