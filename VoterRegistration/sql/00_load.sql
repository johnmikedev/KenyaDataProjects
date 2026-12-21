-- Load the tables, line up county names and work out how many adults each county has now.
--
-- Register: IEBC press release of 15 December 2026, county annex (voters by age band and sex, 8 December 2026).
-- 2022 register by county: thenumbers.co.ke county table (registered now minus new since 2022).
-- Census: people by county, sex and single year of age, August 2019 (KNBS Vol III, table 2.3).
-- Deaths: WHO Global Health Observatory life tables for Kenya, probability of dying by age group, 2019 to 2023.

CREATE OR REPLACE TABLE county_key AS
SELECT * FROM read_csv_auto('data/county_name_key.csv');

-- Register by age band and sex. IEBC spells a few counties its own way, so names go through the key.
CREATE OR REPLACE TABLE register_age_sex AS
SELECT k.county,
       male_18_35, female_18_35, total_18_35,
       male_36_plus, female_36_plus, total_36_plus,
       total AS registered
FROM read_csv_auto('data/iebc_county_age_sex_2026-12-08.csv') r
JOIN county_key k ON k.iebc_name = r.county_iebc;

CREATE OR REPLACE TABLE register_2022 AS
SELECT county,
       registered_2026_12_08 - new_since_2022 AS registered_2022,
       new_since_2022
FROM read_csv_auto('data/iebc_voters_by_county_2026-12-08.csv');

-- Census by single year of age. 100+ is kept as 100. The 682 people with no age are left out.
CREATE OR REPLACE TABLE census AS
SELECT k.county,
       CASE WHEN c.Age = '100+' THEN 100 ELSE TRY_CAST(c.Age AS INTEGER) END AS age_2019,
       c.Male AS male, c.Female AS female
FROM read_csv_auto('data/knbs_v3_t2_3_county_single_age.csv') c
JOIN county_key k ON k.census_name = c.County
WHERE c.Age <> 'Not Stated';

-- Yearly chance of surviving at each age, from WHO's five-year probability of dying (nqx),
-- averaged over 2019 to 2023. WHO's last group (85 and over) has nqx = 1 by definition,
-- so for 85 and over I assume 80% survive each year.
CREATE OR REPLACE TABLE survival_year AS
WITH q AS (
  SELECT sex, age_from, COALESCE(age_to, 200) AS age_to, AVG(nqx) AS nqx
  FROM read_csv_auto('data/who_kenya_life_table_nqx_2019_2023.csv')
  WHERE sex IN ('male', 'female')
  GROUP BY ALL
), ages AS (SELECT range AS age FROM range(0, 121))
SELECT q.sex, ages.age,
       CASE WHEN q.age_from >= 85 THEN 0.80
            ELSE power(1 - q.nqx, 1.0 / (q.age_to - q.age_from + 1)) END AS s
FROM q JOIN ages ON ages.age BETWEEN q.age_from AND q.age_to;

-- Census night was 24 August 2019, the register date is 8 December 2026: 7.3 years.
-- Someone aged a in 2019 has to survive the years at ages a to a+6, plus a third of the year at a+7.
CREATE OR REPLACE TABLE survival_to_2026 AS
SELECT a.sex, a.age AS age_2019,
       exp(SUM(ln(y.s) * CASE WHEN y.age = a.age + 7 THEN 1.0 / 3 ELSE 1 END)) AS p
FROM survival_year a
JOIN survival_year y ON y.sex = a.sex AND y.age BETWEEN a.age AND a.age + 7
WHERE a.age <= 100
GROUP BY ALL;

-- People counted in 2019, aged forward to December 2026 with deaths taken out.
-- Someone aged 11 in August 2019 turned 18 by August 2026, so age 11 and over in 2019 means adult now.
-- 18 to 35 now is about 11 to 28 in 2019. Newly eligible since the 2022 register closed is about 11 to 15.
CREATE OR REPLACE TABLE census_2026 AS
SELECT c.county, c.age_2019,
       c.male + c.female                       AS people_2019,
       c.male * m.p                            AS male_now,
       c.female * f.p                          AS female_now,
       c.male * m.p + c.female * f.p           AS people_now
FROM census c
JOIN survival_to_2026 m ON m.sex = 'male'   AND m.age_2019 = c.age_2019
JOIN survival_to_2026 f ON f.sex = 'female' AND f.age_2019 = c.age_2019;

CREATE OR REPLACE TABLE adults AS
SELECT county,
       SUM(people_2019) FILTER (WHERE age_2019 >= 11)               AS adults_no_deaths,
       SUM(people_now)  FILTER (WHERE age_2019 >= 11)               AS adults,
       SUM(people_now)  FILTER (WHERE age_2019 BETWEEN 11 AND 28)   AS adults_18_35,
       SUM(people_now)  FILTER (WHERE age_2019 >= 29)               AS adults_36_plus,
       SUM(male_now)    FILTER (WHERE age_2019 BETWEEN 11 AND 28)   AS men_18_35,
       SUM(female_now)  FILTER (WHERE age_2019 BETWEEN 11 AND 28)   AS women_18_35,
       SUM(male_now)    FILTER (WHERE age_2019 >= 29)               AS men_36_plus,
       SUM(female_now)  FILTER (WHERE age_2019 >= 29)               AS women_36_plus,
       SUM(people_now)  FILTER (WHERE age_2019 BETWEEN 11 AND 15)   AS newly_eligible
FROM census_2026
GROUP BY county;

CREATE OR REPLACE TABLE county_rates AS
SELECT r.county, r.registered, p.registered_2022, p.new_since_2022,
       r.total_18_35 AS registered_18_35, r.total_36_plus AS registered_36_plus,
       r.male_18_35, r.female_18_35, r.male_36_plus, r.female_36_plus,
       a.*  EXCLUDE (county)
FROM register_age_sex r
JOIN register_2022 p USING (county)
JOIN adults a USING (county);
