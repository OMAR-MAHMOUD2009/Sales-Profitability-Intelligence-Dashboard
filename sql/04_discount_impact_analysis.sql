-- 04_discount_impact_analysis.sql
-- Analysis of discount buckets vs sales volume, total profit, and average profit margin.

SELECT 
    CASE 
        WHEN discount = 0 THEN '0% (No Discount)'
        WHEN discount > 0 AND discount <= 0.10 THEN '1% - 10%'
        WHEN discount > 0.10 AND discount <= 0.20 THEN '11% - 20%'
        WHEN discount > 0.20 AND discount <= 0.40 THEN '21% - 40%'
        ELSE '> 40% (Heavy Discount)'
    END AS discount_tier,
    COUNT(*) AS line_item_count,
    SUM(quantity) AS total_quantity_sold,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct,
    ROUND(AVG(profit), 2) AS avg_profit_per_item
FROM orders
GROUP BY discount_tier
ORDER BY MIN(discount);
