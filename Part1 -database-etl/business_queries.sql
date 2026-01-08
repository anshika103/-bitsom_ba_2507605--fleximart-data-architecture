-- Query 1: Customer Purchase History
-- Business Question: Generate a detailed report showing each customer's name, email, total number of orders placed, and total amount spent. Include only customers who have placed at least 2 orders and spent more than ₹5,000. Order by total amount spent in descending order.
-- Expected to return customers with 2+ orders and >5000 spent
SELECT 
    CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
    c.email,
    COUNT(s.transaction_id) AS total_orders,
    SUM(s.quantity * s.unit_price) AS total_spent
FROM customers c
JOIN sales s ON c.customer_id = s.customer_id
GROUP BY c.customer_id, c.first_name, c.last_name, c.email
HAVING COUNT(s.transaction_id) >= 2 
   AND SUM(s.quantity * s.unit_price) > 5000
ORDER BY total_spent DESC;

-- Query 2: Product Sales Analysis
-- Business Question: For each product category, show the category name, number of different products sold, total quantity sold, and total revenue generated. Only include categories that have generated more than ₹10,000 in revenue. Order by total revenue descending.
-- Expected to return categories with >10000 revenue
SELECT 
    p.category,
    COUNT(DISTINCT p.product_id) AS num_products,
    SUM(s.quantity) AS total_quantity_sold,
    SUM(s.quantity * s.unit_price) AS total_revenue
FROM products p
JOIN sales s ON p.product_id = s.product_id
GROUP BY p.category
HAVING SUM(s.quantity * s.unit_price) > 10000
ORDER BY total_revenue DESC;

-- Query 3: Monthly Sales Trend
-- Business Question: Show monthly sales trends for the year 2024. For each month, display the month name, total number of orders, total revenue, and the running total of revenue (cumulative revenue from January to that month).
-- Expected to show monthly and cumulative revenue
SET datestyle = 'iso, mdy';
SELECT 
    TO_CHAR(parsed_date, 'Month') AS month_name,
    COUNT(transaction_id) AS total_orders,
    SUM(quantity * unit_price) AS monthly_revenue,
    SUM(SUM(quantity * unit_price)) OVER (ORDER BY EXTRACT(MONTH FROM parsed_date)) AS cumulative_revenue
FROM (
    SELECT *, 
    CASE 
        WHEN transaction_date LIKE '%/%' THEN 
            CASE 
                WHEN CAST(SPLIT_PART(transaction_date, '/', 1) AS INTEGER) > 12 THEN TO_DATE(transaction_date, 'DD/MM/YYYY')
                ELSE TO_DATE(transaction_date, 'MM/DD/YYYY')
            END
        WHEN transaction_date LIKE '__-__-____' THEN TO_DATE(transaction_date, 'MM-DD-YYYY')
        ELSE transaction_date::DATE 
    END AS parsed_date
    FROM sales
) sub
WHERE EXTRACT(YEAR FROM parsed_date) = 2024
GROUP BY EXTRACT(MONTH FROM parsed_date), TO_CHAR(parsed_date, 'Month')
ORDER BY EXTRACT(MONTH FROM parsed_date);