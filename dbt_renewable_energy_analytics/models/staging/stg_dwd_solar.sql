select
    cast(timestamp as timestamp) as timestamp,
    cast(station_id as string) as station_id,
    cast(solar_radiation as float64) as solar_radiation
from `renewable-energy-platform-a1.energy_weather.dwd_solar`