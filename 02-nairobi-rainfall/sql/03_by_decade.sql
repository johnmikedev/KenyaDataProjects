-- Decade averages: yearly rain, heavy-rain days (20 mm or more) and temperatures.
-- 2021 to 2025 is a half decade, labelled as such.
WITH y AS (
    SELECT year,
        SUM(rain_mm)                                     AS rain_mm,
        SUM(CASE WHEN rain_mm >= 20 THEN 1 ELSE 0 END)   AS heavy_days,
        AVG(tmax_c)                                      AS tmax_c,
        AVG(tmin_c)                                      AS tmin_c
    FROM daily_season
    GROUP BY year
)
SELECT
    CASE WHEN year >= 2021 THEN '2021-2025' ELSE CAST(year - (year - 1981) % 10 AS VARCHAR) || '-' || CAST(year - (year - 1981) % 10 + 9 AS VARCHAR) END AS period,
    COUNT(*)                     AS years,
    ROUND(AVG(rain_mm))          AS avg_rain_mm,
    ROUND(AVG(heavy_days), 1)    AS avg_heavy_days,
    ROUND(AVG(tmax_c), 2)        AS avg_tmax_c,
    ROUND(AVG(tmin_c), 2)        AS avg_tmin_c
FROM y
GROUP BY period
ORDER BY period;
