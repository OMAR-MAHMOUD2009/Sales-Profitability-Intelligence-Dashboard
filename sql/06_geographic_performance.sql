-- 06_geographic_performance.sql
-- Geographical revenue and profit contribution by Market and Region, highlighting profit leaks.

SELECT 
    market,
    region,
    COUNT(DISTINCT country) AS country_count,
    COUNT(DISTINCT order_id) AS order_count,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct,
    ROUND(AVG(shipping_cost), 2) AS avg_shipping_cost
FROM orders
GROUP BY market, region
ORDER BY total_sales DESC;
