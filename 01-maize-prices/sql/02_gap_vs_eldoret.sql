-- How much more a bag costs in each city than in Eldoret, the heart of the
-- maize belt, comparing the same month only.
WITH eld AS (
    SELECT month, price_kes AS eldoret_kes
    FROM wholesale_bag
    WHERE market = 'Eldoret town (Uasin Gishu)'
)
SELECT
    w.market,
    COUNT(*)                                                    AS shared_months,
    ROUND(AVG(w.price_kes - e.eldoret_kes))                     AS avg_gap_kes,
    ROUND(100 * AVG(w.price_kes / e.eldoret_kes - 1), 1)        AS avg_gap_pct,
    ROUND(100 * AVG(CASE WHEN w.price_kes > e.eldoret_kes THEN 1 ELSE 0 END), 1)
                                                                AS pct_months_dearer
FROM wholesale_bag w
JOIN eld e USING (month)
WHERE w.market <> 'Eldoret town (Uasin Gishu)'
GROUP BY w.market
ORDER BY avg_gap_pct DESC;
