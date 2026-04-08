{{ config(
    materialized='table',
    partition_by={
      "field": "timestamp",
      "data_type": "timestamp",
      "granularity": "day"
    },
    cluster_by=["hour"]
) }}

select
    e.timestamp,
    extract(hour from e.timestamp) as hour,
    e.load,
    e.wind_generation,
    e.solar_generation,
    w.wind_speed_avg,
    w.solar_radiation_avg,
    w.temperature_avg,
    w.cloudiness_avg
from {{ ref('stg_opsd_germany') }} e
left join {{ ref('int_weather_hourly') }} w
    on e.timestamp = w.timestamp