with wind as (
    select
        timestamp,
        avg(wind_speed) as wind_speed_avg
    from {{ ref('stg_dwd_wind') }}
    group by timestamp
),

solar as (
    select
        timestamp,
        avg(solar_radiation) as solar_radiation_avg
    from {{ ref('stg_dwd_solar') }}
    group by timestamp
),

temperature as (
    select
        timestamp,
        avg(temperature) as temperature_avg
    from {{ ref('stg_dwd_air_temperature') }}
    group by timestamp
),

cloudiness as (
    select
        timestamp,
        avg(cloudiness) as cloudiness_avg
    from {{ ref('stg_dwd_cloudiness') }}
    group by timestamp
)

select
    coalesce(wind.timestamp, solar.timestamp, temperature.timestamp, cloudiness.timestamp) as timestamp,
    wind.wind_speed_avg,
    solar.solar_radiation_avg,
    temperature.temperature_avg,
    cloudiness.cloudiness_avg
from wind
full outer join solar
    on wind.timestamp = solar.timestamp
full outer join temperature
    on coalesce(wind.timestamp, solar.timestamp) = temperature.timestamp
full outer join cloudiness
    on coalesce(wind.timestamp, solar.timestamp, temperature.timestamp) = cloudiness.timestamp