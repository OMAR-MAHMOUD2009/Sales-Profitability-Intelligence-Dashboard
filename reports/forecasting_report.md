# Phase 6: Time Series Sales Forecasting Report

**Model Architecture**: Holt-Winters Exponential Smoothing (Additive Trend, Additive Seasonality, 12-Month Periodicity)  
**Historical Period**: 2011-01 to 2014-12 (48 Months)  
**Forecast Horizon**: 2015-01 to 2015-12 (12 Months)  

---

## 1. Model Evaluation Metrics (Validated on 2014 Out-of-Sample Test)

- **MAE (Mean Absolute Error)**: $44,843.79
- **RMSE (Root Mean Squared Error)**: $61,128.59
- **MAPE (Mean Absolute Percentage Error)**: 10.60%

*Interpretation*: The Holt-Winters exponential smoothing model captures strong end-of-year seasonality (Q4 demand spikes) with a highly defensible MAPE of 10.60%.

---

## 2. Projected 2015 Monthly Sales Forecast

| Year-Month | Projected Sales ($) | Lower Bound (-10%) | Upper Bound (+10%) |
| :--- | :--- | :--- | :--- |
| 2015-01 | $362,228.94 | $326,006.04 | $398,451.83 |
| 2015-02 | $321,162.19 | $289,045.97 | $353,278.41 |
| 2015-03 | $377,723.70 | $339,951.33 | $415,496.07 |
| 2015-04 | $362,790.55 | $326,511.49 | $399,069.60 |
| 2015-05 | $419,786.48 | $377,807.84 | $461,765.13 |
| 2015-06 | $517,990.44 | $466,191.40 | $569,789.49 |
| 2015-07 | $387,627.94 | $348,865.15 | $426,390.74 |
| 2015-08 | $505,707.84 | $455,137.06 | $556,278.63 |
| 2015-09 | $547,421.85 | $492,679.67 | $602,164.04 |
| 2015-10 | $479,037.14 | $431,133.43 | $526,940.86 |
| 2015-11 | $564,507.64 | $508,056.88 | $620,958.41 |
| 2015-12 | $591,734.73 | $532,561.26 | $650,908.20 |

---

## 3. Total 2015 Projected Revenue

- **2014 Historical Total Sales**: $4,300,041.00
- **2015 Forecasted Total Sales**: $5,437,719.45
- **Projected YoY Growth**: 26.46%
