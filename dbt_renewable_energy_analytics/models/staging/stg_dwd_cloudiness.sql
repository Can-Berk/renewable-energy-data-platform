select
    cast(timestamp as timestamp) as timestamp,
    cast(station_id as string) as station_id,
    cast(cloudiness as float64) as cloudiness
from {{ source('raw', 'dwd_cloudiness') }}