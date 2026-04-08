select
    cast(timestamp as timestamp) as timestamp,
    cast(station_id as string) as station_id,
    cast(cloudiness as float64) as cloudiness
from `renewable-energy-platform-a1.energy_weather.dwd_cloudiness`