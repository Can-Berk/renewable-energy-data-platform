from __future__ import annotations

import pandas as pd

from ingestion.config import DWD_BASE_URL, PROCESSED_DIR, RAW_DIR, STATION_IDS
from ingestion.utils import (
    download_bytes,
    ensure_dir,
    filter_project_window,
    find_data_file_in_zip,
    list_zip_names_from_dwd_index,
    parse_dwd_timestamp,
    read_txt_from_zip,
    save_bytes,
)

DATASET = "air_temperature"
DWD_SUBPATH = f"{DWD_BASE_URL}/{DATASET}/historical"
ZIP_PREFIX = "stundenwerte_TU_"


def find_zip_filename_for_station(station_id: str) -> str:
    zip_names = list_zip_names_from_dwd_index(DWD_SUBPATH + "/", ZIP_PREFIX)
    matches = [name for name in zip_names if f"_{station_id}_" in name]

    if not matches:
        raise FileNotFoundError(f"No historical air temperature ZIP found for station {station_id}")
    if len(matches) > 1:
        raise ValueError(
            f"Multiple historical air temperature ZIPs found for station {station_id}: {matches}"
        )

    return matches[0]


def build_zip_url(station_id: str) -> str:
    filename = find_zip_filename_for_station(station_id)
    return f"{DWD_SUBPATH}/{filename}"


def process_station(station_id: str) -> pd.DataFrame:
    filename = find_zip_filename_for_station(station_id)
    url = build_zip_url(station_id)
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

    expected = {"STATIONS_ID", "MESS_DATUM", "TT_TU"}
    missing = expected - set(df.columns)
    if missing:
        raise ValueError(
            f"Station {station_id}: missing columns {missing}. "
            f"Available columns: {df.columns.tolist()}"
        )

    df = df[["STATIONS_ID", "MESS_DATUM", "TT_TU"]].copy()
    df["timestamp"] = parse_dwd_timestamp(df["MESS_DATUM"])
    df["station_id"] = df["STATIONS_ID"].astype(str).str.zfill(5)
    df["temperature"] = pd.to_numeric(df["TT_TU"], errors="coerce")

    df = df[["timestamp", "station_id", "temperature"]]
    df = df.dropna(subset=["timestamp"])
    df = filter_project_window(df)

    return df


def main() -> None:
    ensure_dir(RAW_DIR / "dwd" / DATASET)
    ensure_dir(PROCESSED_DIR)

    frames = [process_station(station_id) for station_id in STATION_IDS]
    df = pd.concat(frames, ignore_index=True).sort_values(["timestamp", "station_id"])

    output_path = PROCESSED_DIR / "dwd_air_temperature.csv"
    df.to_csv(output_path, index=False)

    print(f"Saved {len(df)} rows to {output_path}")
    print(df.head())
    print(df.dtypes)


if __name__ == "__main__":
    main()