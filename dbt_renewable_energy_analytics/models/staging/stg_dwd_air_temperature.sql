select
    cast(timestamp as timestamp) as timestamp,
    cast(station_id as string) as station_id,
    cast(temperature as float64) as temperature
from {{ source('raw', 'dwd_air_temperature') }}