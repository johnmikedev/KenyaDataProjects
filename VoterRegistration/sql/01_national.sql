-- Kenya as a whole (the 47 counties; voters abroad and in prisons aren't in any county).
SELECT SUM(registered)                                                   AS registered,
       ROUND(SUM(adults))                                                AS adults,
       ROUND(100.0 * SUM(registered) / SUM(adults), 1)                   AS pct_registered,
       ROUND(100.0 * SUM(registered) / SUM(adults_no_deaths), 1)         AS pct_registered_no_deaths,
       ROUND(SUM(adults) - SUM(registered))                              AS not_registered,
       ROUND(100.0 * SUM(registered_18_35) / SUM(adults_18_35), 1)       AS pct_18_35,
       ROUND(100.0 * SUM(registered_36_plus) / SUM(adults_36_plus), 1)   AS pct_36_plus,
       ROUND(100.0 * SUM(male_18_35) / SUM(men_18_35), 1)                AS pct_men_18_35,
       ROUND(100.0 * SUM(female_18_35) / SUM(women_18_35), 1)            AS pct_women_18_35,
       ROUND(100.0 * SUM(male_36_plus) / SUM(men_36_plus), 1)            AS pct_men_36_plus,
       ROUND(100.0 * SUM(female_36_plus) / SUM(women_36_plus), 1)        AS pct_women_36_plus,
       SUM(new_since_2022)                                               AS new_since_2022,
       ROUND(SUM(newly_eligible))                                        AS newly_eligible
FROM county_rates;
