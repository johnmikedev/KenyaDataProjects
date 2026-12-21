-- Young women against young men, widest gap first.
SELECT county,
       ROUND(100.0 * male_18_35 / men_18_35, 1)              AS pct_men_18_35,
       ROUND(100.0 * female_18_35 / women_18_35, 1)          AS pct_women_18_35,
       ROUND(100.0 * male_18_35 / men_18_35
           - 100.0 * female_18_35 / women_18_35, 1)          AS gap_pts
FROM county_rates
ORDER BY gap_pts DESC;
