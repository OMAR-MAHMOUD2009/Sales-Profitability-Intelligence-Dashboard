# Power BI Data Model Architecture & Star Schema Design

This document details the data model design for building the E-Commerce Sales Intelligence dashboard in Power BI.

---

## 1. Schema Architecture (Star Schema)

The model adheres to standard dimensional modeling best practices using a **Star Schema** centered around `Fact_Orders`.

```
           +--------------------+
           |     Dim_Customer   |
           +--------------------+
           | * customer_name    |
           |   segment          |
           +---------+----------+
                     | 1
                     |
                     | *
+--------------------+--------------------+          +--------------------+
|                    Fact_Orders          |--------->|     Dim_Date       |
+-----------------------------------------+ *      1 +--------------------+
| * order_id                              |          | * order_date (PK)  |
| * product_id                            |          |   year             |
| * customer_name                         |          |   quarter          |
| * order_date                            |          |   month_name       |
|   ship_mode                             |          |   year_month       |
|   market, region, country, state        |          +--------------------+
|   sales, quantity, discount, profit     |
|   shipping_cost, shipping_days          |          +--------------------+
+--------------------+--------------------+--------->|     Dim_Product    |
                     | *                   *       1 +--------------------+
                     |                               | * product_id (PK)  |
                     | 1                             |   product_name     |
           +---------+----------+                    |   category         |
           |    Dim_Geography   |                    |   sub_category     |
           +--------------------+                    +--------------------+
           | * state, country   |
           |   market, region   |
           +--------------------+
```

---

## 2. Table Specifications

### Fact Table: `Fact_Orders`
- **Granularity**: 1 row per order product line item (51,290 rows).
- **Foreign Keys**: `customer_name`, `product_id`, `order_date`, `state` + `country`.
- **Measures**: `sales`, `quantity`, `discount`, `profit`, `shipping_cost`, `shipping_days`.

### Dimension Table: `Dim_Customer`
- **Granularity**: 1 row per unique customer (795 rows).
- **Attributes**: `customer_name` (PK), `segment`.

### Dimension Table: `Dim_Product`
- **Granularity**: 1 row per unique product (10,292 rows).
- **Attributes**: `product_id` (PK), `product_name`, `category`, `sub_category`.

### Dimension Table: `Dim_Geography`
- **Granularity**: 1 row per unique State + Country combination (1,094 rows).
- **Attributes**: `state`, `country`, `region`, `market`.

### Dimension Table: `Dim_Date`
- **Granularity**: 1 row per calendar day (2011-01-01 to 2015-12-31).
- **Attributes**: `Date` (PK), `Year`, `Quarter`, `Month`, `MonthName`, `DayOfWeek`, `IsWeekend`.

---

## 3. Relationships & Cardinality

1. `Dim_Customer[customer_name]` 1 : * `Fact_Orders[customer_name]` (Single Direction Filter)
2. `Dim_Product[product_id]` 1 : * `Fact_Orders[product_id]` (Single Direction Filter)
3. `Dim_Date[Date]` 1 : * `Fact_Orders[order_date]` (Single Direction Filter, Marked as Date Table)
4. `Dim_Geography[state]` 1 : * `Fact_Orders[state]` (Single Direction Filter)
