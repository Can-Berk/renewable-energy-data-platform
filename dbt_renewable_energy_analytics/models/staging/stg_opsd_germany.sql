select
    cast(timestamp as timestamp) as timestamp,
    cast(load as float64) as load,
    cast(wind_generation as float64) as wind_generation,
    cast(solar_generation as float64) as solar_generation
from `renewable-energy-platform-a1.energy_weather.opsd_germany`