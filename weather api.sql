Create database live_data_platform;
USE live_data_platform;

Create table weather_data (
   id int auto_increment primary key,
   recorded_at datetime,
   temperature float,
   humidity int,
   wind_speed float
);

use live_data_platform;
select * from weather_data;
SELECT COUNT(*) FROM weather_data;

SELECT
    AVG(temperature) AS avg_temperature,
    AVG(humidity) AS avg_humidity,
    AVG(wind_speed) AS avg_wind_speed
FROM weather_data;

SELECT
    MAX(temperature) AS highest_temperature,
    MIN(temperature) AS lowest_temperature
FROM weather_data;

SELECT
    recorded_at,
    temperature,
    humidity,
    wind_speed
FROM weather_data
ORDER BY recorded_at DESC;

SELECT COUNT(*) AS total_records
FROM weather_data;