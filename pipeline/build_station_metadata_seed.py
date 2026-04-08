from pathlib import Path
import pandas as pd

INPUT_PATH = Path("data/reference/ST_Stundenwerte_Beschreibung_Stationen.txt")
OUTPUT_PATH = Path("dbt_renewable_energy_analytics/seeds/station_metadata.csv")


def main() -> None:
    if not INPUT_PATH.exists():
        raise FileNotFoundError(f"Missing input file: {INPUT_PATH}")

    df = pd.read_fwf(INPUT_PATH, skiprows=2, encoding="latin1")

    df.columns = [
        "station_id",
        "from_date",
        "to_date",
        "station_height",
        "latitude",
        "longitude",
        "station_name",
        "state",
    ]

    df["station_id"] = df["station_id"].astype(str).str.zfill(5)
    df["station_name"] = df["station_name"].astype(str).str.strip()
    df["state"] = df["state"].astype(str).str.strip()

    df = df.sort_values("station_id")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print(f"Saved {len(df)} rows to {OUTPUT_PATH}")
    print(df)


if __name__ == "__main__":
    main()