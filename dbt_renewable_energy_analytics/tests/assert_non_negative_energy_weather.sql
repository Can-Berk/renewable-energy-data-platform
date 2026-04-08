select *
from {{ ref('fct_energy_weather_hourly') }}
where
    wind_speed_avg < 0
    or solar_radiation_avg < 0
    or load < 0
    or wind_generation < 0
    or solar_generation < 0