from pathlib import Path

from ingestion.utils import download_bytes, ensure_dir, save_bytes

STATION_METADATA_URL = (
    "https://opendata.dwd.de/climate_environment/CDC/observations_germany/"
    "climate/hourly/solar/ST_Stundenwerte_Beschreibung_Stationen.txt"
)

OUTPUT_PATH = Path("data/reference/ST_Stundenwerte_Beschreibung_Stationen.txt")


def main() -> None:
    ensure_dir(OUTPUT_PATH.parent)

    if OUTPUT_PATH.exists():
        print(f"Skipping download, file already exists: {OUTPUT_PATH}")
    else:
        content = download_bytes(STATION_METADATA_URL)
        save_bytes(content, OUTPUT_PATH)

    print(f"Saved station metadata to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()