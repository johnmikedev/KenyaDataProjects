-- Daily weather for central Nairobi from the Open-Meteo historical API
-- (ERA5 reanalysis, about 25 km grid). The first three lines of the file are
-- location metadata, so the table starts on line 4.
CREATE OR REPLACE TABLE daily AS
SELECT
    CAST(time AS DATE)                       AS day,
    CAST("precipitation_sum (mm)" AS DOUBLE) AS rain_mm,
    CAST("temperature_2m_max (°C)" AS DOUBLE) AS tmax_c,
    CAST("temperature_2m_min (°C)" AS DOUBLE) AS tmin_c
FROM read_csv('data/nairobi_daily_1981_2025.csv', skip = 3, header = true);

-- Kenya's two rainy seasons: the long rains (March to May) and the short rains (October to December).
CREATE OR REPLACE VIEW daily_season AS
SELECT *,
    EXTRACT(year FROM day)  AS year,
    CASE
        WHEN EXTRACT(month FROM day) BETWEEN 3 AND 5  THEN 'Long rains (Mar to May)'
        WHEN EXTRACT(month FROM day) BETWEEN 10 AND 12 THEN 'Short rains (Oct to Dec)'
        ELSE 'Rest of year'
    END AS season
FROM daily;
