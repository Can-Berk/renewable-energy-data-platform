select
    timestamp,

    -- national
    wind_generation,
    solar_generation,

    -- weather
    wind_speed_avg,
    solar_radiation_avg,
    cloudiness_avg,
    temperature_avg

from {{ ref('fct_energy_weather_hourly') }}