-- Average wholesale price of a 90 kg bag by market and year.
-- Only years with at least 10 months of prices, so one odd month can't drag a year.
SELECT
    market,
    EXTRACT(year FROM month)        AS year,
    COUNT(*)                        AS months,
    ROUND(AVG(price_kes))           AS avg_bag_kes
FROM wholesale_bag
GROUP BY market, year
HAVING COUNT(*) >= 10
ORDER BY market, year;
