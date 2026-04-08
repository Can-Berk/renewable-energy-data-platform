select
    cast(station_id as string) as station_id,
    cast(station_name as string) as station_name,
    cast(state as string) as state,
    cast(station_height as int64) as station_height,
    cast(latitude as float64) as latitude,
    cast(longitude as float64) as longitude
from {{ ref('station_metadata') }}
where station_id in {{ selected_station_ids() }}