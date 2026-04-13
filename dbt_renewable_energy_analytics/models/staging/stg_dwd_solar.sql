select
    cast(timestamp as timestamp) as timestamp,
    cast(station_id as string) as station_id,
    cast(solar_radiation as float64) as solar_radiation
from {{ source('raw', 'dwd_solar') }}