-- The five wettest and five driest years for each rainy season.
WITH s AS (
    SELECT year, season, ROUND(SUM(rain_mm), 1) AS rain_mm
    FROM daily_season
    WHERE season <> 'Rest of year'
    GROUP BY year, season
), r AS (
    SELECT *,
        ROW_NUMBER() OVER (PARTITION BY season ORDER BY rain_mm DESC) AS wet_rank,
        ROW_NUMBER() OVER (PARTITION BY season ORDER BY rain_mm ASC)  AS dry_rank,
        ROUND(MEDIAN(rain_mm) OVER (PARTITION BY season), 1)          AS season_median_mm
    FROM s
)
SELECT season, CASE WHEN wet_rank <= 5 THEN 'wettest' ELSE 'driest' END AS kind,
       year, rain_mm, season_median_mm, ROUND(rain_mm / season_median_mm, 2) AS vs_median
FROM r
WHERE wet_rank <= 5 OR dry_rank <= 5
ORDER BY season, kind, rain_mm DESC;
