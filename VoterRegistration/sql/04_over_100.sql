-- Counties where the register holds more people aged 36 and over than live there,
-- after taking out deaths since 2019.
SELECT county,
       registered_36_plus,
       ROUND(adults_36_plus)                                 AS adults_36_plus,
       ROUND(100.0 * registered_36_plus / adults_36_plus, 1) AS pct_36_plus,
       ROUND(registered_36_plus - adults_36_plus)            AS extra
FROM county_rates
WHERE registered_36_plus > adults_36_plus
ORDER BY pct_36_plus DESC;
