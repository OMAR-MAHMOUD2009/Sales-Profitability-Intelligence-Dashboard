# Phase 1: Data Quality & Audit Report

**Dataset**: Kaggle Global Superstore Sales (`SuperStoreOrders.csv`)  
**Audit Date**: August 2026  
**Auditor**: Senior Data Analyst / Engineer  

---

## 1. Executive Summary

A comprehensive data quality audit was conducted on the raw `SuperStoreOrders.csv` dataset. The dataset represents global e-commerce transactions across 4 calendar years (2011–2014).

- **Total Records**: 51,290 transaction line items
- **Total Attributes**: 21 columns
- **Unique Orders**: 25,035 distinct orders (average of ~2.05 items per order)
- **Total Revenue**: $12,642,905.00
- **Total Profit**: $1,469,045.02
- **Missing Values**: 0 (0.00%) across all 21 attributes
- **Exact Duplicate Rows**: 0 (0.00%)

---

## 2. Column Inventory & Data Schema

| Column Name | Raw Data Type | Recommended Data Type | Description | Sample Value |
| :--- | :--- | :--- | :--- | :--- |
| `order_id` | String (`object`) | String (`category`/`str`) | Unique identifier for order | `AG-2011-2040` |
| `order_date` | String (`object`) | Datetime (`datetime64[ns]`) | Date order was placed | `1/1/2011` / `18-06-2014` |
| `ship_date` | String (`object`) | Datetime (`datetime64[ns]`) | Date order was shipped | `6/1/2011` / `20-06-2014` |
| `ship_mode` | String (`object`) | Categorical | Shipping method (4 unique) | `Standard Class`, `Second Class` |
| `customer_name` | String (`object`) | String | Customer full name (795 unique) | `Toby Vance` |
| `segment` | String (`object`) | Categorical | Customer market segment (3 unique) | `Consumer`, `Corporate`, `Home Office` |
| `state` | String (`object`) | String | State/Province (1,094 unique) | `Budapest`, `California` |
| `country` | String (`object`) | String | Destination country (147 unique) | `Hungary`, `United States` |
| `market` | String (`object`) | Categorical | Major region market (7 unique) | `APAC`, `EU`, `US`, `LATAM`, `EMEA` |
| `region` | String (`object`) | Categorical | Sub-region (13 unique) | `Central`, `Oceania`, `North` |
| `product_id` | String (`object`) | String | Product identifier (10,292 unique) | `OFF-SU-10000618` |
| `category` | String (`object`) | Categorical | High-level product category (3 unique)| `Office Supplies`, `Furniture`, `Tech` |
| `sub_category` | String (`object`) | Categorical | Detailed sub-category (17 unique) | `Storage`, `Chairs`, `Phones` |
| `product_name` | String (`object`) | String | Descriptive product name (3,788 unique)| `Tenex Lockers, Blue` |
| `sales` | String (`object`) | Float (`float64`) | Total gross sales amount | `"1,200"` / `"408"` |
| `quantity` | Integer (`int64`) | Integer (`int64`) | Quantity of items ordered (1–14) | `2` |
| `discount` | Float (`float64`) | Float (`float64`) | Percentage discount (0.00–0.85) | `0.1` |
| `profit` | Float (`float64`) | Float (`float64`) | Net profit / loss amount | `35.46` |
| `shipping_cost` | Float (`float64`) | Float (`float64`) | Cost incurred for shipping | `8.17` |
| `order_priority` | String (`object`) | Categorical | Priority level (4 unique) | `High`, `Medium`, `Critical`, `Low` |
| `year` | Integer (`int64`) | Integer (`int64`) | Order year (2011–2014) | `2011` |

---

## 3. Data Anomalies & Cleaning Requirements

1. **`sales` Column Formatting**:  
   The `sales` attribute is stored as a string (`object`) because some values contain comma thousands separators (e.g. `1,200`). **Action**: Strip commas and parse as `float64`.
2. **Date Parsing Constraints**:  
   `order_date` and `ship_date` contain mixed date formats (`M/D/YYYY` and `DD-MM-YYYY`). **Action**: Parse using flexible mixed date parsing (`pd.to_datetime(..., format='mixed')`).
3. **Negative Profit Line Items**:  
   12,543 out of 51,290 records (24.46%) show negative profit values (losses down to -$6,599.98). This is not a data bug, but a critical business finding tied to steep discounting (>20%).
4. **Shipping Latency**:  
   `ship_date` - `order_date` ranges between 0 and 7 days. 0 records have negative latency (`ship_date < order_date`).
5. **Categorical Consistency**:  
   No leading/trailing whitespace anomalies detected in categories or sub-categories.

---

## 4. Key Relationships & Primary Keys

- **Primary Key**: `order_id` + `product_id` + line index forms the composite key.
- **Entities**:
  - `Customer` (795 unique customer names)
  - `Product` (10,292 product IDs across 17 sub-categories)
  - `Geography` (147 countries, 13 regions, 7 markets)
  - `Order` (25,035 distinct orders containing 51,290 line items)
