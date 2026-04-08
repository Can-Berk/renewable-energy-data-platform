select
    date(timestamp) as date_day,
    avg(load) as avg_load,
    avg(wind_generation) as avg_wind_generation,
    avg(solar_generation) as avg_solar_generation,
    avg(wind_speed_avg) as avg_wind_speed,
    avg(solar_radiation_avg) as avg_solar_radiation,
    avg(temperature_avg) as avg_temperature,
    avg(cloudiness_avg) as avg_cloudiness
from {{ ref('fct_energy_weather_hourly') }}
group by 1
order by 1