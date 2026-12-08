-- Retail maize per kg in four dryland markets against the Eldoret wholesale
-- price turned into a per-kg figure (bag / 90). Same months only.
WITH eld AS (
    SELECT month, price_kes / 90.0 AS eldoret_kg
    FROM wholesale_bag
    WHERE market = 'Eldoret town (Uasin Gishu)'
)
SELECT
    r.market,
    COUNT(*)                                        AS shared_months,
    ROUND(AVG(r.price_kes), 1)                      AS avg_retail_kg,
    ROUND(AVG(e.eldoret_kg), 1)                     AS avg_eldoret_wholesale_kg,
    ROUND(AVG(r.price_kes / e.eldoret_kg), 2)       AS times_eldoret
FROM retail_kg r
JOIN eld e USING (month)
GROUP BY r.market
ORDER BY times_eldoret DESC;
