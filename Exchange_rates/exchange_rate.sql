USE live_data_platform;

CREATE TABLE exchange_rates (
    id INT AUTO_INCREMENT PRIMARY KEY,
    recorded_at DATETIME,
    base_currency VARCHAR(10),
    currency VARCHAR(10),
    exchange_rate FLOAT
);

Select * from exchange_rates;

SELECT Date, Currency, COUNT(*) AS duplicates
FROM (
    SELECT DATE(recorded_at) AS Date, currency
    FROM exchange_rates
    GROUP BY DATE(recorded_at), currency
) AS daily_rates
GROUP BY Date, Currency
HAVING COUNT(*) > 1;

SELECT currency, COUNT(*) AS total_records
FROM exchange_rates
GROUP BY currency
HAVING COUNT(*) > 1;

SET SQL_SAFE_UPDATES = 0;

DELETE e1
FROM exchange_rates e1
JOIN exchange_rates e2
ON e1.currency = e2.currency
AND e1.base_currency = e2.base_currency
AND e1.id > e2.id;

SELECT currency, COUNT(*) AS total_records
FROM exchange_rates
GROUP BY currency;

ALTER TABLE exchange_rates
ADD COLUMN rate_date DATE;

UPDATE exchange_rates
SET rate_date = DATE(recorded_at);

ALTER TABLE exchange_rates
ADD CONSTRAINT unique_exchange_rate
UNIQUE (rate_date, base_currency, currency);

SELECT rate_date, currency, COUNT(*) AS total_records
FROM exchange_rates
GROUP BY rate_date, currency
HAVING COUNT(*) > 1;