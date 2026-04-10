{{ config(materialized='table') }}

select
    corr(wind_generation, wind_speed_avg) as wind_corr,

    corr(solar_generation, solar_radiation_avg) as solar_radiation_corr,

    corr(solar_generation, cloudiness_avg) as cloudiness_corr,

    corr(solar_generation, temperature_avg) as temperature_corr

from {{ ref('energy_weather_features') }}