from __future__ import annotations

import pandas as pd

from ingestion.config import DWD_BASE_URL, PROCESSED_DIR, RAW_DIR, STATION_IDS
from ingestion.utils import (
    download_bytes,
    ensure_dir,
    filter_project_window,
    find_data_file_in_zip,
    parse_dwd_timestamp,
    read_txt_from_zip,
    save_bytes,
)

DATASET = "solar"
DWD_SUBPATH = f"{DWD_BASE_URL}/{DATASET}"
ZIP_PREFIX = "stundenwerte_ST_"
ZIP_SUFFIX = "_row.zip"


def build_zip_url(station_id: str) -> str:
    return f"{DWD_SUBPATH}/{ZIP_PREFIX}{station_id}{ZIP_SUFFIX}"


def process_station(station_id: str) -> pd.DataFrame:
    url = build_zip_url(station_id)
    filename = f"{ZIP_PREFIX}{station_id}{ZIP_SUFFIX}"
    raw_zip_path = RAW_DIR / "dwd" / DATASET / filename

    if raw_zip_path.exists():
        print(f"Skipping download, file already exists: {raw_zip_path}")
        zip_bytes = raw_zip_path.read_bytes()
    else:
        zip_bytes = download_bytes(url)
        save_bytes(zip_bytes, raw_zip_path)

    member_name = find_data_file_in_zip(zip_bytes, preferred_prefixes=[ZIP_PREFIX])
    df = read_txt_from_zip(zip_bytes, member_name)
    df.columns = df.columns.str.strip()

    expected = {"STATIONS_ID", "MESS_DATUM", "FG_LBERG"}
    missing = expected - set(df.columns)
    if missing:
        raise ValueError(
            f"Station {station_id}: missing columns {missing}. "
            f"Available columns: {df.columns.tolist()}"
        )

    df = df[["STATIONS_ID", "MESS_DATUM", "FG_LBERG"]].copy()
    df["timestamp"] = parse_dwd_timestamp(df["MESS_DATUM"])
    df["timestamp"] = df["timestamp"].dt.floor("h")    # Intra-hour timestamps are normalized to hourly timestamps.
    df["station_id"] = df["STATIONS_ID"].astype(str).str.zfill(5)
    df["solar_radiation"] = pd.to_numeric(df["FG_LBERG"], errors="coerce")

    df = df[["timestamp", "station_id", "solar_radiation"]]
    df = df.dropna(subset=["timestamp"])
    df = filter_project_window(df)

    return df


def main() -> None:
    ensure_dir(RAW_DIR / "dwd" / DATASET)
    ensure_dir(PROCESSED_DIR)

    frames = [process_station(station_id) for station_id in STATION_IDS]
    df = pd.concat(frames, ignore_index=True).sort_values(["timestamp", "station_id"])

    output_path = PROCESSED_DIR / "dwd_solar.csv"
    df.to_csv(output_path, index=False)

    print(f"Saved {len(df)} rows to {output_path}")
    print(df.head())
    print(df.dtypes)


if __name__ == "__main__":
    main()