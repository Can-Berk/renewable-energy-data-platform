select
    s.station_name,
    s.state,
    count(*) as hourly_rows,
    round(avg(f.wind_speed), 2) as avg_wind_speed,
    round(avg(f.solar_radiation), 2) as avg_solar_radiation,
    round(avg(f.temperature), 2) as avg_temperature
from {{ ref('fct_weather_station_hourly') }} f
join {{ ref('dim_station') }} s
    on f.station_id = s.station_id
group by 1, 2
order by 1