from __future__ import annotations

import io
import zipfile
from pathlib import Path
from typing import Iterable

import pandas as pd
import requests

from ingestion.config import PROJECT_END, PROJECT_START


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def filter_project_window(df: pd.DataFrame, timestamp_col: str = "timestamp") -> pd.DataFrame:
    start = pd.Timestamp(PROJECT_START)
    end = pd.Timestamp(PROJECT_END)
    return df[(df[timestamp_col] >= start) & (df[timestamp_col] < end)].copy()


def read_csv_with_flexible_sep(path_or_buffer) -> pd.DataFrame:
    return pd.read_csv(path_or_buffer, sep=";", na_values=["-999", "-999.0", "####", "#####"])


def parse_dwd_timestamp(series: pd.Series) -> pd.Series:
    s = series.astype(str).str.strip()

    # Solar files can look like YYYYMMDDHH:MM
    ts = pd.to_datetime(s, format="%Y%m%d%H:%M", errors="coerce", utc=True)

    # Fallback for hourly files like YYYYMMDDHH
    missing = ts.isna()
    if missing.any():
        ts.loc[missing] = pd.to_datetime(
            s.loc[missing],
            format="%Y%m%d%H",
            errors="coerce",
            utc=True,
        )

    return ts


def download_bytes(url: str, timeout: int = 120) -> bytes:
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()
    return response.content


def save_bytes(content: bytes, output_path: Path) -> None:
    ensure_dir(output_path.parent)
    output_path.write_bytes(content)


def find_data_file_in_zip(zip_bytes: bytes, preferred_prefixes: Iterable[str]) -> str:
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        names = zf.namelist()

        # First try the originally expected prefixes
        for prefix in preferred_prefixes:
            for name in names:
                filename = Path(name).name
                if filename.startswith(prefix) and filename.endswith(".txt"):
                    return name

        # Fallback for DWD archives where the actual data file starts with "produkt_"
        # and metadata files start with "Metadaten_"
        for name in names:
            filename = Path(name).name
            if (
                filename.endswith(".txt")
                and filename.startswith("produkt_")
                and not filename.startswith("Metadaten_")
            ):
                return name

    raise FileNotFoundError(f"No matching data file found for prefixes: {list(preferred_prefixes)}")


def read_txt_from_zip(zip_bytes: bytes, member_name: str) -> pd.DataFrame:
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        with zf.open(member_name) as f:
            df = read_csv_with_flexible_sep(f)
            df.columns = df.columns.str.strip()
            return df
        
def list_zip_names_from_dwd_index(url: str, prefix: str) -> list[str]:
    response = requests.get(url, timeout=120)
    response.raise_for_status()

    names: list[str] = []

    for line in response.text.splitlines():
        line = line.strip()
        if not line or prefix not in line or ".zip" not in line:
            continue

        start = line.find(prefix)
        end = line.find(".zip", start)

        if start != -1 and end != -1:
            filename = line[start:end + 4]
            names.append(filename)

    # remove duplicates while keeping order
    unique_names: list[str] = []
    seen = set()

    for name in names:
        if name not in seen:
            seen.add(name)
            unique_names.append(name)

    return unique_names