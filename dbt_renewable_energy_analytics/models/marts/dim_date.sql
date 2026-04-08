select distinct
    timestamp,
    date(timestamp) as date_day,
    extract(year from timestamp) as year,
    extract(month from timestamp) as month,
    extract(day from timestamp) as day,
    extract(hour from timestamp) as hour,
    extract(dayofweek from timestamp) as day_of_week,
    case
        when extract(dayofweek from timestamp) in (1, 7) then true
        else false
    end as is_weekend
from {{ ref('fct_energy_weather_hourly') }}