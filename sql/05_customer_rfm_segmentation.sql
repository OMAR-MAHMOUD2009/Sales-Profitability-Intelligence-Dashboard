-- 05_customer_rfm_segmentation.sql
-- Customer performance, order frequency, total monetary spend, total profit generated, and average order value.

WITH CustomerMetrics AS (
    SELECT 
        customer_name,
        segment,
        COUNT(DISTINCT order_id) AS total_orders,
        COUNT(*) AS total_items_purchased,
        MAX(order_date) AS last_order_date,
        ROUND(SUM(sales), 2) AS total_spend,
        ROUND(SUM(profit), 2) AS total_profit,
        ROUND(AVG(sales), 2) AS avg_item_value,
        ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct
    FROM orders
    GROUP BY customer_name, segment
)
SELECT 
    customer_name,
    segment,
    total_orders,
    total_items_purchased,
    last_order_date,
    total_spend,
    total_profit,
    avg_item_value,
    profit_margin_pct,
    DENSE_RANK() OVER (ORDER BY total_spend DESC) AS revenue_rank,
    DENSE_RANK() OVER (ORDER BY total_profit DESC) AS profit_rank
FROM CustomerMetrics
ORDER BY total_spend DESC
LIMIT 25;
