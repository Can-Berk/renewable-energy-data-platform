select
    count(*) as total_rows,
    countif(wind_speed_avg is null) as wind_speed_null_rows,
    round(100 * countif(wind_speed_avg is null) / count(*), 2) as wind_speed_null_pct,

    countif(solar_radiation_avg is null) as solar_radiation_null_rows,
    round(100 * countif(solar_radiation_avg is null) / count(*), 2) as solar_radiation_null_pct,

    countif(temperature_avg is null) as temperature_null_rows,
    round(100 * countif(temperature_avg is null) / count(*), 2) as temperature_null_pct,

    countif(cloudiness_avg is null) as cloudiness_null_rows,
    round(100 * countif(cloudiness_avg is null) / count(*), 2) as cloudiness_null_pct
from {{ ref('fct_energy_weather_hourly') }}