-- Net new voters since the 2022 register, per 100 people who came of age in that time.
-- New voters here is the county's register now minus its 2022 register, so it is net of
-- people who moved their registration in or out and anyone removed from the roll.
SELECT county,
       new_since_2022,
       ROUND(newly_eligible)                              AS newly_eligible,
       ROUND(100.0 * new_since_2022 / newly_eligible, 1)  AS new_per_100_eligible
FROM county_rates
ORDER BY new_per_100_eligible;
