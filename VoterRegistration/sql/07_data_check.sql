-- Totals to check against the sources.
SELECT (SELECT COUNT(*) FROM county_rates)                       AS counties_joined,          -- 47
       (SELECT SUM(registered) FROM register_age_sex)            AS registered_sum,           -- IEBC county annex: 25,425,975
       (SELECT SUM(total_18_35) FROM register_age_sex)           AS registered_18_35_sum,     -- 9,857,997 (national 9,861,040 incl. abroad and prisons)
       (SELECT SUM(registered_2022) FROM register_2022)          AS registered_2022_sum,      -- 22,120,458 less abroad and prisons
       (SELECT SUM(male + female) FROM census)                   AS census_people,            -- KNBS 47,564,296 less 1,524 intersex and 682 age not stated
       (SELECT ROUND(SUM(people_now)) FROM census_2026)          AS same_people_alive_2026,
       (SELECT ROUND(p, 4) FROM survival_to_2026 WHERE sex = 'female' AND age_2019 = 30) AS p_survive_f30,
       (SELECT ROUND(p, 4) FROM survival_to_2026 WHERE sex = 'male' AND age_2019 = 60)   AS p_survive_m60;
