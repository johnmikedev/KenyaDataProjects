-- Straight-line trend in yearly mean max and min temperature, in °C per decade.
WITH y AS (
    SELECT year, AVG(tmax_c) AS tmax_c, AVG(tmin_c) AS tmin_c
    FROM daily_season GROUP BY year
)
SELECT
    ROUND(10 * REGR_SLOPE(tmax_c, year), 3) AS tmax_c_per_decade,
    ROUND(10 * REGR_SLOPE(tmin_c, year), 3) AS tmin_c_per_decade,
    ROUND(REGR_R2(tmax_c, year), 2)         AS tmax_r2,
    ROUND(REGR_R2(tmin_c, year), 2)         AS tmin_r2,
    MIN(year) AS from_year, MAX(year) AS to_year
FROM y;
