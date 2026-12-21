-- Every county, lowest share registered first.
SELECT county,
       registered,
       ROUND(adults)                                         AS adults,
       ROUND(100.0 * registered / adults, 1)                 AS pct_registered,
       ROUND(adults - registered)                            AS not_registered,
       ROUND(100.0 * registered_18_35 / adults_18_35, 1)     AS pct_18_35,
       ROUND(100.0 * registered_36_plus / adults_36_plus, 1) AS pct_36_plus,
       ROUND(100.0 * female_18_35 / women_18_35, 1)          AS pct_women_18_35,
       ROUND(100.0 * male_18_35 / men_18_35, 1)              AS pct_men_18_35,
       new_since_2022,
       ROUND(newly_eligible)                                 AS newly_eligible,
       ROUND(100.0 * new_since_2022 / newly_eligible, 1)     AS new_per_100_eligible
FROM county_rates
ORDER BY pct_registered;
