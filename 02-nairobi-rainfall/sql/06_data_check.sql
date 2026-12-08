-- Completeness: every day present, no missing values.
SELECT
    MIN(day) AS first_day, MAX(day) AS last_day, COUNT(*) AS days,
    DATE_DIFF('day', MIN(day), MAX(day)) + 1 AS expected_days,
    SUM(CASE WHEN rain_mm IS NULL OR tmax_c IS NULL OR tmin_c IS NULL THEN 1 ELSE 0 END) AS rows_with_gaps
FROM daily;
