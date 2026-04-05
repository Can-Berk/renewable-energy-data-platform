from pathlib import Path

import pandas as pd

from ingestion.config import OPSD_URL, PROCESSED_DIR, RAW_DIR
from ingestion.utils import ensure_dir, filter_project_window

COLUMNS_TO_KEEP = {
    "utc_timestamp": "timestamp",
    "DE_load_actual_entsoe_transparency": "load",
    "DE_wind_generation_actual": "wind_generation",
    "DE_solar_generation_actual": "solar_generation",
}


def main() -> None:
    ensure_dir(RAW_DIR / "opsd")
    ensure_dir(PROCESSED_DIR)

    raw_path = RAW_DIR / "opsd" / "time_series_60min_singleindex.csv"
    if not raw_path.exists():
        df = pd.read_csv(OPSD_URL)
        df.to_csv(raw_path, index=False)
    else:
        df = pd.read_csv(raw_path)

    missing = [col for col in COLUMNS_TO_KEEP if col not in df.columns]
    if missing:
        raise ValueError(f"Missing expected columns: {missing}")

    df = df[list(COLUMNS_TO_KEEP.keys())].rename(columns=COLUMNS_TO_KEEP)
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
    df = df.dropna(subset=["timestamp"])
    df = filter_project_window(df)

    output_path = PROCESSED_DIR / "opsd_germany.csv"
    df.to_csv(output_path, index=False)

    print(f"Saved {len(df)} rows to {output_path}")
    print(df.head())
    print(df.dtypes)


if __name__ == "__main__":
    main()