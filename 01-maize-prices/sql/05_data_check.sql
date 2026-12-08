-- Coverage check: months with a price per market, and the gaps.
SELECT
    market,
    MIN(month)                                                      AS first_month,
    MAX(month)                                                      AS last_month,
    COUNT(*)                                                        AS months_with_price,
    DATE_DIFF('month', MIN(month), MAX(month)) + 1 - COUNT(*)       AS missing_months
FROM wholesale_bag
GROUP BY market
ORDER BY market;
