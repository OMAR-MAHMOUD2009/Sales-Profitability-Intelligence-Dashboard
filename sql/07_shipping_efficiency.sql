-- 07_shipping_efficiency.sql
-- Shipping performance by Ship Mode and Priority: latency, shipping cost, and revenue impact.

SELECT 
    ship_mode,
    order_priority,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(AVG(shipping_days), 1) AS avg_shipping_days,
    ROUND(SUM(shipping_cost), 2) AS total_shipping_cost,
    ROUND(AVG(shipping_cost), 2) AS avg_shipping_cost_per_item,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct
FROM orders
GROUP BY ship_mode, order_priority
ORDER BY total_orders DESC;
