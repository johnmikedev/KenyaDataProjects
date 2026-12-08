-- The dearest month on record in each wholesale market, and how far it sat
-- above that market's median for the whole period.
WITH ranked AS (
    SELECT
        market,
        month,
        price_kes,
        MEDIAN(price_kes) OVER (PARTITION BY market)                     AS median_kes,
        ROW_NUMBER() OVER (PARTITION BY market ORDER BY price_kes DESC)  AS rk
    FROM wholesale_bag
)
SELECT
    market,
    month                                    AS peak_month,
    ROUND(price_kes)                         AS peak_bag_kes,
    ROUND(median_kes)                        AS median_bag_kes,
    ROUND(price_kes / median_kes, 2)         AS peak_vs_median
FROM ranked
WHERE rk = 1
ORDER BY peak_vs_median DESC;
