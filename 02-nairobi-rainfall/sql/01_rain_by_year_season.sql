-- Rain per year, split by season. A rainy day is 1 mm or more.
SELECT
    year,
    season,
    ROUND(SUM(rain_mm), 1)                              AS rain_mm,
    SUM(CASE WHEN rain_mm >= 1 THEN 1 ELSE 0 END)       AS rainy_days
FROM daily_season
GROUP BY year, season
ORDER BY year, season;
