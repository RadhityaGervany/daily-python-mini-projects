
-- 1. Total revenue
SELECT
    SUM(revenue) AS total_revenue
FROM sales;


-- 2. Total transactions
SELECT
    COUNT(*) AS total_transactions
FROM sales;


-- 3. Revenue by product
SELECT
    product,
    SUM(revenue) AS total_revenue
FROM sales
GROUP BY product
ORDER BY total_revenue DESC;


-- 4. Revenue by category
SELECT
    category,
    SUM(revenue) AS total_revenue
FROM sales
GROUP BY category
ORDER BY total_revenue DESC;


-- 5. Monthly revenue
SELECT
    strftime('%Y-%m', transaction_date) AS month,
    SUM(revenue) AS total_revenue
FROM sales
GROUP BY month
ORDER BY month;


-- 6. Top customers
SELECT
    customer_id,
    COUNT(*) AS total_transactions,
    SUM(revenue) AS total_spending
FROM sales
GROUP BY customer_id
ORDER BY total_spending DESC
LIMIT 10;


-- 7. Average transaction value
SELECT
    AVG(revenue) AS average_transaction_value
FROM sales;


-- 8. Products with revenue above 5 million
SELECT
    product,
    SUM(revenue) AS total_revenue
FROM sales
GROUP BY product
HAVING SUM(revenue) > 5000000
ORDER BY total_revenue DESC;
