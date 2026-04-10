{{ config(materialized='table') }}

select
    date(timestamp) as date_day,

    avg(wind_generation) as avg_wind_generation,
    avg(solar_generation) as avg_solar_generation,

    avg(wind_speed_avg) as avg_wind_speed,
    avg(solar_radiation_avg) as avg_solar_radiation,
    avg(cloudiness_avg) as avg_cloudiness,
    avg(temperature_avg) as avg_temperature

from {{ ref('energy_weather_features') }}
group by 1
order by 1