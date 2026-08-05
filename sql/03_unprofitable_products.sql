-- 03_unprofitable_products.sql
-- Identification of products with high sales volume but negative cumulative profit (Profit Leaks).

SELECT 
    product_id,
    product_name,
    category,
    sub_category,
    COUNT(*) AS total_transactions,
    SUM(quantity) AS total_quantity,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(AVG(discount) * 100, 2) AS avg_discount_pct
FROM orders
GROUP BY product_id, product_name, category, sub_category
HAVING SUM(profit) < 0
ORDER BY total_profit ASC
LIMIT 20;
