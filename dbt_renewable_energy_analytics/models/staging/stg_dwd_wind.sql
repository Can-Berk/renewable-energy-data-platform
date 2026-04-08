select
    cast(timestamp as timestamp) as timestamp,
    cast(station_id as string) as station_id,
    cast(wind_speed as float64) as wind_speed
from `renewable-energy-platform-a1.energy_weather.dwd_wind`