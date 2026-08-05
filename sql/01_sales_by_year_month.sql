-- 01_sales_by_year_month.sql
-- Monthly sales, profit, order volume, and Month-over-Month growth rates using CTEs and Window functions.

WITH MonthlyStats AS (
    SELECT 
        year_month,
        order_year,
        order_month,
        COUNT(DISTINCT order_id) AS total_orders,
        SUM(sales) AS total_sales,
        SUM(profit) AS total_profit,
        ROUND(SUM(profit) / SUM(sales) * 100, 2) AS profit_margin_pct
    FROM orders
    GROUP BY year_month, order_year, order_month
)
SELECT 
    year_month,
    order_year,
    order_month,
    total_orders,
    ROUND(total_sales, 2) AS total_sales,
    ROUND(total_profit, 2) AS total_profit,
    profit_margin_pct,
    ROUND(LAG(total_sales, 1) OVER (ORDER BY year_month), 2) AS prev_month_sales,
    ROUND((total_sales - LAG(total_sales, 1) OVER (ORDER BY year_month)) / LAG(total_sales, 1) OVER (ORDER BY year_month) * 100, 2) AS mom_sales_growth_pct
FROM MonthlyStats
ORDER BY year_month;
