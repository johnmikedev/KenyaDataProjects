-- The gap between older and younger adults, widest first.
SELECT county,
       ROUND(100.0 * registered_18_35 / adults_18_35, 1)     AS pct_18_35,
       ROUND(100.0 * registered_36_plus / adults_36_plus, 1) AS pct_36_plus,
       ROUND(100.0 * registered_36_plus / adults_36_plus
           - 100.0 * registered_18_35 / adults_18_35, 1)     AS gap_pts,
       ROUND(adults_18_35 - registered_18_35)                AS young_not_registered
FROM county_rates
ORDER BY gap_pts DESC;
