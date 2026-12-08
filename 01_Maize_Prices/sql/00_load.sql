-- Load WFP market prices for maize in Kenya.
-- Row 2 of the WFP file is an HXL tag row (#date, #adm1+name, ...), so skip it.
CREATE OR REPLACE TABLE prices AS
SELECT
    CAST(date AS DATE)      AS month,
    admin1                  AS region,
    market,
    commodity,
    unit,
    pricetype,
    priceflag,
    CAST(price AS DOUBLE)   AS price_kes
FROM read_csv('data/wfp_maize_prices_kenya.csv', header = true, skip = 0, all_varchar = true)
WHERE date NOT LIKE '#%'
  AND priceflag LIKE 'actual%';

-- Wholesale white maize, one 90 kg bag, in the four big markets WFP tracked
-- from 2006 to early 2020. This is the long, consistent series.
CREATE OR REPLACE VIEW wholesale_bag AS
SELECT month, market, price_kes
FROM prices
WHERE pricetype = 'Wholesale'
  AND commodity = 'Maize (white)'
  AND unit = '90 KG'
  AND market IN ('Nairobi', 'Mombasa', 'Kisumu', 'Eldoret town (Uasin Gishu)');

-- Retail white maize per kg in markets WFP followed for the whole 2006 to 2020 run.
CREATE OR REPLACE VIEW retail_kg AS
SELECT month, market, price_kes
FROM prices
WHERE pricetype = 'Retail'
  AND commodity = 'Maize (white)'
  AND unit = 'KG'
  AND market IN ('Kitui', 'Lodwar (Turkana)', 'Mandera', 'Marsabit');
