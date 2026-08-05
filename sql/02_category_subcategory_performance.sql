-- 02_category_subcategory_performance.sql
-- Performance breakdown by Category and Sub-Category ranked by revenue.

SELECT 
    category,
    sub_category,
    COUNT(DISTINCT order_id) AS order_count,
    SUM(quantity) AS total_units_sold,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct,
    ROUND(AVG(discount) * 100, 2) AS avg_discount_pct,
    ROUND(SUM(sales) / SUM(quantity), 2) AS avg_unit_price
FROM orders
GROUP BY category, sub_category
ORDER BY total_sales DESC;
