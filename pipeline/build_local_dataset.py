from pathlib import Path

import pandas as pd

PROCESSED_DIR = Path("data/processed")


def load_csv(name: str) -> pd.DataFrame:
    path = PROCESSED_DIR / name
    return pd.read_csv(path, parse_dates=["timestamp"])


def aggregate_weather(df: pd.DataFrame, value_col: str, output_col: str) -> pd.DataFrame:
    result = (
        df.groupby("timestamp", as_index=False)[value_col]
        .mean()
        .rename(columns={value_col: output_col})
        .sort_values("timestamp")
    )
    return result


def main() -> None:
    opsd = load_csv("opsd_germany.csv")

    wind = load_csv("dwd_wind.csv")
    solar = load_csv("dwd_solar.csv")
    temperature = load_csv("dwd_air_temperature.csv")
    cloudiness = load_csv("dwd_cloudiness.csv")

    wind_agg = aggregate_weather(wind, "wind_speed", "wind_speed_avg")
    solar_agg = aggregate_weather(solar, "solar_radiation", "solar_radiation_avg")
    temp_agg = aggregate_weather(temperature, "temperature", "temperature_avg")
    cloud_agg = aggregate_weather(cloudiness, "cloudiness", "cloudiness_avg")

    weather = wind_agg.merge(solar_agg, on="timestamp", how="outer")
    weather = weather.merge(temp_agg, on="timestamp", how="outer")
    weather = weather.merge(cloud_agg, on="timestamp", how="outer")

    final_df = opsd.merge(weather, on="timestamp", how="left").sort_values("timestamp")

    output_path = PROCESSED_DIR / "energy_weather_joined.csv"
    final_df.to_csv(output_path, index=False)

    print(f"Saved {len(final_df)} rows to {output_path}")
    print(final_df.head())
    print(final_df.isna().sum())


if __name__ == "__main__":
    main()