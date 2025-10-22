{{ config(
    materialized='table',
    unique_key='id'
)}}

WITH source as (
  SELECT *
  FROM {{ source('dev', 'raw_weather_data')}}
),
de_dup as (
    SELECT *,
      row_number() over(partition by time order by inserted_at) as rn 
    FROM source

)

SELECT
  id,
  city,
  temperature,
  weather_description,
  wind_speed,
  time as weather_time_local,
  (inserted_at + (utc_offset || 'hours')::interval) as inserted_at_local
from de_dup
WHERE rn = 1