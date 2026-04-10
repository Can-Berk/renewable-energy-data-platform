select
    s.station_name,
    s.state,

    avg(f.wind_speed) as avg_wind_speed,
    avg(f.solar_radiation) as avg_solar_radiation

from {{ ref('fct_weather_station_hourly') }} f
join {{ ref('dim_station') }} s
    on f.station_id = s.station_id

group by 1, 2