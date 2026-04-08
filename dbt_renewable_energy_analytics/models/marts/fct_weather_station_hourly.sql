{{ config(
    materialized='table',
    partition_by={
      "field": "timestamp",
      "data_type": "timestamp",
      "granularity": "day"
    },
    cluster_by=["station_id"]
) }}

with wind as (
    select
        timestamp,
        station_id,
        wind_speed
    from {{ ref('stg_dwd_wind') }}
),

solar as (
    select
        timestamp,
        station_id,
        solar_radiation
    from {{ ref('stg_dwd_solar') }}
),

temperature as (
    select
        timestamp,
        station_id,
        temperature
    from {{ ref('stg_dwd_air_temperature') }}
),

cloudiness as (
    select
        timestamp,
        station_id,
        cloudiness
    from {{ ref('stg_dwd_cloudiness') }}
)

select
    coalesce(w.timestamp, s.timestamp, t.timestamp, c.timestamp) as timestamp,
    coalesce(w.station_id, s.station_id, t.station_id, c.station_id) as station_id,
    w.wind_speed,
    s.solar_radiation,
    t.temperature,
    c.cloudiness
from wind w
full outer join solar s
    on w.timestamp = s.timestamp
   and w.station_id = s.station_id
full outer join temperature t
    on coalesce(w.timestamp, s.timestamp) = t.timestamp
   and coalesce(w.station_id, s.station_id) = t.station_id
full outer join cloudiness c
    on coalesce(w.timestamp, s.timestamp, t.timestamp) = c.timestamp
   and coalesce(w.station_id, s.station_id, t.station_id) = c.station_id