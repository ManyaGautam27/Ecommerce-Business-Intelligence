
-- ==========================================
-- E-COMMERCE BUSINESS ANALYSIS
-- DAY 6: BASIC SQL QUERIES
-- ==========================================

-- 1. Display first 10 customers
SELECT *
FROM customers
LIMIT 10;


-- 2. Total number of customers
SELECT COUNT(DISTINCT customer_unique_id) AS total_customers
FROM customers;


-- 3. Total number of orders
SELECT COUNT(DISTINCT order_id) AS total_orders
FROM orders;


-- 4. Orders by status
SELECT
    order_status,
    COUNT(*) AS total_orders
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;


-- 5. Total delivered orders
SELECT COUNT(*) AS delivered_orders
FROM orders
WHERE order_status = 'delivered';


-- 6. Total cancelled orders
SELECT COUNT(*) AS cancelled_orders
FROM orders
WHERE order_status = 'canceled';


-- 7. Total item revenue from delivered orders
SELECT ROUND(SUM(item_revenue), 2) AS total_revenue
FROM order_level;


-- 8. Average order value
SELECT ROUND(AVG(item_revenue), 2) AS average_order_value
FROM order_level;


-- 9. Monthly revenue
SELECT
    month,
    ROUND(revenue, 2) AS monthly_revenue
FROM monthly_sales
ORDER BY month;


-- 10. Monthly number of orders
SELECT
    month,
    orders AS total_orders
FROM monthly_sales
ORDER BY month;


-- 11. Top 10 product categories by revenue
SELECT
    product_category_name_english,
    ROUND(revenue, 2) AS total_revenue
FROM category_sales
ORDER BY revenue DESC
LIMIT 10;


-- 12. Top 10 product categories by units sold
SELECT
    product_category_name_english,
    units_sold
FROM category_sales
ORDER BY units_sold DESC
LIMIT 10;


-- 13. Payment method analysis
SELECT
    payment_type,
    payment_count,
    ROUND(payment_value, 2) AS total_payment
FROM payment_analysis
ORDER BY payment_value DESC;


-- 14. Top 10 customers by spending
SELECT
    customer_id,
    ROUND(monetary, 2) AS total_spending
FROM customer_rfm
ORDER BY monetary DESC
LIMIT 10;


-- 15. Average delivery time
SELECT
    ROUND(AVG(delivery_days), 2) AS average_delivery_days
FROM order_level;


-- 16. Number of late deliveries
SELECT
    COUNT(*) AS late_delivered_orders
FROM order_level
WHERE delivered_late = 1;


-- 17. Delivery performance by state
SELECT
    customer_state,
    COUNT(*) AS total_orders,
    ROUND(AVG(delivery_days), 2) AS average_delivery_days,
    SUM(delivered_late) AS late_orders
FROM order_level
GROUP BY customer_state
ORDER BY late_orders DESC;


-- 18. Customer segments
SELECT
    segment,
    COUNT(*) AS customer_count
FROM customer_rfm
GROUP BY segment
ORDER BY customer_count DESC;


-- 19. Revenue by customer segment
SELECT
    segment,
    ROUND(SUM(monetary), 2) AS total_revenue
FROM customer_rfm
GROUP BY segment
ORDER BY total_revenue DESC;


-- 20. Customer review score distribution
SELECT
    review_score,
    COUNT(*) AS total_reviews
FROM order_reviews
GROUP BY review_score
ORDER BY review_score;
