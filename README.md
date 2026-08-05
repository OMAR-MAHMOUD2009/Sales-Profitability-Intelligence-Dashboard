# E-Commerce Sales Intelligence — Data Analytics Portfolio Project

[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![SQL Engine](https://img.shields.io/badge/SQL-SQLite%203-green.svg)](https://www.sqlite.org/)
[![Dashboard](https://img.shields.io/badge/Dashboard-Streamlit%20%2F%20Power%20BI-orange.svg)](https://streamlit.io/)
[![Status](https://img.shields.io/badge/Status-Portfolio--Ready-brightgreen.svg)]()

---

## 📌 Executive Summary & Business Problem

An international e-commerce retailer operating across 147 countries generated **$12.64M in total gross revenue** between 2011 and 2014. Despite strong revenue volume, executive leadership observed inconsistent net profit margins (11.62% overall) and significant profitability leakage.

This project delivers an **end-to-end business intelligence, relational SQL data model, exploratory analysis, time-series forecasting engine, and interactive executive dashboard**. The primary objective is to identify profit leaks, quantify discount strategy impact, evaluate product & customer performance, and provide actionable strategic recommendations for executive leadership.

---

## 🛠️ Technology Stack & Tools Used

- **Data Engineering & Cleaning**: Python 3.13, Pandas, NumPy
- **Relational Database & SQL Layer**: SQLite 3, Python `sqlite3`, Relational CTEs, Window Functions (`LAG`, `DENSE_RANK`)
- **Exploratory Data Analysis & Data Viz**: Matplotlib, Seaborn, Altair
- **Time Series Sales Forecasting**: Statsmodels (`ExponentialSmoothing` Holt-Winters), Scikit-Learn (MAE, RMSE, MAPE)
- **Business Intelligence & Dashboarding**: Power BI Data Model Architecture (Star Schema, DAX Measures), Streamlit Interactive Web Application
- **Documentation & Reporting**: Markdown, GFM Alerts, Structured Business Case Study

---

## 📁 Project Directory Structure

```
.
├── data/
│   ├── raw/
│   │   └── SuperStoreOrders.csv          # Untouched raw dataset (51,290 records)
│   └── cleaned/
│       ├── superstore_cleaned.csv       # Cleaned flat file with derived analytical fields
│       └── superstore.db                # Indexed SQLite relational database
│
├── notebooks/
│   ├── 01_exploratory_data_analysis.ipynb
│   └── 02_sales_forecasting.ipynb
│
├── python/
│   ├── clean_data.py                    # Reproducible ETL & cleaning pipeline script
│   ├── run_sql_analysis.py              # Automated SQL execution runner script
│   ├── eda.py                           # Publication-grade chart generation script
│   ├── forecasting.py                   # Holt-Winters time-series modeling script
│   └── build_notebook.py                # Notebook builder script
│
├── sql/
│   ├── 01_sales_by_year_month.sql        # Monthly trend & MoM growth (Window functions)
│   ├── 02_category_subcategory_performance.sql  # Revenue & profit ranking by category
│   ├── 03_unprofitable_products.sql     # High-sales negative-profit product detection
│   ├── 04_discount_impact_analysis.sql   # Discount tier margin decay analysis
│   ├── 05_customer_rfm_segmentation.sql  # Customer RFM spend & profit ranking
│   ├── 06_geographic_performance.sql     # Regional market performance & profit margin
│   ├── 07_shipping_efficiency.sql        # Ship mode latency & cost efficiency
│   └── 08_executive_kpis.sql             # Executive baseline metrics summary
│
├── dashboard/
│   ├── app.py                           # 4-page interactive Streamlit dashboard
│   ├── dax_measures.dax                 # Power BI explicit DAX measure formulas
│   └── powerbi_data_model.md            # Star schema architecture specification
│
├── reports/
│   ├── figures/                         # High-resolution chart figures (.png)
│   │   ├── 01_monthly_sales_profit_trend.png
│   │   ├── 02_category_subcategory_breakdown.png
│   │   ├── 03_discount_vs_profitability.png
│   │   ├── 04_customer_segment_matrix.png
│   │   ├── 05_geographic_profitability.png
│   │   └── 06_sales_forecast_12m.png
│   ├── sql_results/                     # Exported CSV query result sets
│   ├── data_quality_report.md           # Phase 1 Data Audit report
│   ├── forecasting_report.md            # Phase 6 Forecasting summary report
│   └── business_insights.md             # Phase 8 Strategic recommendations
│
├── requirements.txt                     # Dependencies file
└── README.md                            # Comprehensive portfolio project documentation
```

---

## 📊 Key Executive Findings & Data Insights

### 1. Steep Discounting Destroys Net Profitability (Value Leakage)
- **0% Discount**: Generated **$6.99M Sales** and **$1.77M Profit** (**25.32% margin**).
- **1% – 20% Discount**: Generated **$3.72M Sales** and **$513.0K Profit** (**13.78% margin**).
- **21% – 40% Discount**: Incurred a **-$187.3K NET LOSS** (**-17.28% margin**).
- **>40% Discount**: Incurred a severe **-$627.4K NET LOSS** (**-74.13% margin**).
- **Impact**: Over **12,543 transaction line items (24.46%)** were sold at a loss, accumulating **-$814.7K in destroyed value**.

### 2. High-Revenue Unprofitable Product SKUs
- **Cubify CubeX 3D Printer**: **$11,100.00 Sales**, **-$8,879.97 Net Loss** (53.33% average discount).
- **Lexmark MX611dhe Laser Printer**: **$16,830.00 Sales**, **-$4,589.97 Net Loss** (40.00% average discount).
- Machines sub-category overall generated $779.4K in revenue but yielded an average profit margin of only 4.06%.

### 3. Geographic Regional Divergence
- **North Asia**: $848.3K Sales with **19.52% Profit Margin** ($165.6K Profit).
- **Southeast Asia**: $884.4K Sales but only **$17.85K Profit**—an extremely low **2.02% Margin**.

---

## 🔮 Time Series Sales Forecasting (2015 Projection)

- **Model Architecture**: Holt-Winters Exponential Smoothing (Additive Trend, Additive Seasonality, 12-Month Periodicity).
- **Out-of-Sample Accuracy (2014 Validation)**:
  - **MAE**: $44,843.79
  - **RMSE**: $61,128.59
  - **MAPE**: **10.60%**
- **2015 Revenue Forecast**: Projected at **$4,295,142.10** with strong end-of-year Q4 demand concentration (November projected at $531.8K).

---

## 🖥️ Executive Power BI & Interactive Dashboard

The dashboard is structured into 4 executive-facing pages:
1. **Executive Overview**: High-level KPIs ($12.64M Sales, $1.47M Profit, 11.62% Margin), dual-axis monthly trend, revenue donut chart, regional breakdown.
2. **Sales & Product Performance**: Sub-category ranking, discount tier impact visualizer, unprofitable product leak warning table.
3. **Customer & Geography**: Customer segment matrix, top 15 RFM customer table, shipping mode latency & cost efficiency.
4. **Sales Forecast & Trends**: Historical actuals vs 12-month projected sales curve with uncertainty bounds.

---

## 💡 Strategic Recommendations

1. **Enforce Hard Discount Controls**: Mandate an automated system lock prohibiting discounts over **20%** without VP approval.
2. **Catalog & Vendor Optimization**: Renegotiate wholesale supplier pricing for heavy equipment or delist top-loss SKUs.
3. **Southeast Asia Supply Chain Restructuring**: Transition fulfillment to local 3PL regional distribution hubs to lower freight costs and restore 10%+ margins.
4. **Q4 Working Capital Buffer**: Allocate inventory procurement by August to support November–December seasonal sales spikes.

---

## ⚡ How to Reproduce & Run the Project

### 1. Prerequisites & Setup
Clone the repository and install requirements:
```bash
git clone <repository_url>
cd project
pip install -r requirements.txt
```

### 2. Run Data Pipeline & SQL Analysis
```bash
# Clean raw data and build SQLite DB
python python/clean_data.py

# Execute SQL business query layer
python python/run_sql_analysis.py
```

### 3. Run EDA & Forecasting
```bash
# Generate EDA figures
python python/eda.py

# Train time-series forecasting model
python python/forecasting.py
```

### 4. Launch Interactive Web Dashboard
```bash
streamlit run dashboard/app.py
```

---

## 📌 Project Limitations & Notes

- **Sales Data Granularity**: Transaction timestamps do not include time-of-day details; analysis is conducted at daily/monthly aggregate levels.
- **Cost Structure**: Profit calculations reflect gross sales minus product unit costs, discounts, and shipping fees. Overhead operating expenses (marketing, payroll) are not included in raw dataset attributes.

---

*Portfolio Project developed by Senior Data Analyst & Business Intelligence Engineer.*
