SELECT COUNT(*) FROM firms;
SELECT COUNT(*) FROM funds;
SELECT COUNT(*) FROM deals;

-- firms = 28
-- funds = 28
-- deals = 29

-- Largest PE firms by AUM

SELECT
firm_name,
aum_clean
FROM firms
ORDER BY aum_clean DESC;

-- Deals by Acquirer

SELECT
acquirer,
COUNT(*)
FROM deals
GROUP BY acquirer
ORDER BY COUNT(*) DESC;

-- Funds by Geography

SELECT
geography,
COUNT(*)
FROM funds
GROUP BY geography;

-- Average Deal Size
SELECT
    ROUND(AVG(deal_value), 2) AS avg_deal_size
FROM deals;

-- Vintage Year Analysis
SELECT
    vintage_year,
    COUNT(*) AS total_funds
FROM funds
GROUP BY vintage_year
ORDER BY vintage_year;SELECT
    vintage_year,
    COUNT(*) AS total_funds
FROM funds
GROUP BY vintage_year
ORDER BY vintage_year;