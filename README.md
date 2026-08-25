# Project FORESIGHT – AI-Powered Demand & Inventory Intelligence Platform

## Project Overview

Project FORESIGHT is a demand forecasting and inventory intelligence platform designed to help businesses predict demand, identify inventory risks, and make better replenishment decisions.

The platform analyzes historical retail transaction, inventory, product, store, customer, and promotion data to generate demand insights and actionable inventory recommendations.

FORESIGHT combines data preparation, exploratory data analysis, feature engineering, demand forecasting, inventory risk analysis, replenishment logic, Power BI dashboards, and a deployed FastAPI scoring service.

---

## Business Problem

Retail businesses need to maintain the right level of inventory to meet customer demand without creating excessive stock.

Poor demand forecasting can lead to:

- Stockouts
- Lost sales
- Excess inventory
- Increased holding costs
- Poor inventory allocation

FORESIGHT addresses these challenges by analyzing historical retail data, identifying inventory risks, forecasting demand, and supporting data-driven replenishment decisions.

Key business questions include:

- Which products are likely to face stockout risk?
- Which products may be overstocked?
- How much inventory should be reordered?
- Which stores and products contribute most to sales?
- How do promotions and sales channels affect demand?
- What are the expected demand trends for 2026?

---

## Objectives

The main objectives of FORESIGHT are:

- Analyze historical retail sales and inventory data.
- Identify important sales and demand patterns.
- Forecast future demand and sales.
- Identify stockout and overstock risks.
- Calculate inventory planning metrics.
- Generate replenishment recommendations.
- Analyze stores, products, categories, customers, channels, and promotions.
- Provide interactive Power BI dashboards.
- Provide a deployed scoring API for demand forecasting.

---

## Dataset

FORESIGHT uses the Synthetic Retail Dataset – 10 Million Transactions, containing simulated retail sales and inventory information for the period 2022–2025.

### Dataset Coverage

- Period: 2022–2025
- Stores: 30
- SKUs: 5,000
- Customers: 10,000
- Original transactions: 9,972,038
- Cleaned transactions: 9,959,019
- Duplicate records removed: 13,019

### Dataset Components

- `sales_transactions.csv` – Historical sales transactions including date, receipt, store, SKU, customer, quantity, price, discount, promotion, and sales value.
- `inventory_snapshot.csv` – Inventory stock information.
- `sku_master.csv` – Product and SKU information.
- `store_master.csv` – Store information.
- `customer_master.csv` – Customer information.
- `promotions.csv` – Promotion information.
- `sku_inventory_flags.csv` – Inventory risk and anomaly indicators.

---

## Data Preparation

The raw sales transaction data was cleaned and prepared before analysis.

### Data Cleaning Steps

- Loaded the raw sales transaction dataset into Python.
- Checked dataset structure and data types.
- Checked missing values.
- Checked duplicate records.
- Removed duplicate transactions.
- Standardized date and numerical fields.
- Validated quantity, price, discount, and sales values.
- Checked invalid and inconsistent records.
- Created a cleaned transaction dataset for analysis and reporting.

### Cleaned Dataset

The cleaned sales dataset contains 9,959,019 records after removing 13,019 duplicate transactions from the original 9,972,038 records.

The cleaned dataset was used for exploratory analysis, feature engineering, forecasting, inventory analysis, and Power BI reporting.

---

## Exploratory Data Analysis

Exploratory Data Analysis was performed to understand sales, customer, product, store, channel, promotion, and inventory patterns.

### Key Areas Analyzed

- Total sales revenue
- Quantity sold
- Yearly sales trends
- Monthly sales trends
- Store performance
- SKU performance
- Category performance
- Sales channel performance
- Promotional transactions
- Customer insights
- Inventory levels
- Stockout indicators
- Overstock indicators
- Inventory risk scores

The EDA findings were used to support forecasting, inventory risk analysis, and dashboard development.

---

## Feature Engineering

Key analytical features included:

- Year
- Month
- Day
- Aggregated sales metrics
- Aggregated quantity metrics
- SKU-level demand
- Store-level demand
- Average monthly demand
- Stock on hand
- Months of stock
- Reorder point
- Target stock
- Risk score
- Priority score
- Recommended order quantity
- Promotion indicators
- Sales channel indicators

---

## Demand Forecasting

Historical monthly sales from 2022–2025 were analyzed to identify demand patterns and recurring seasonal behavior.

The deployed scoring service currently uses a **seasonal-naive forecasting approach**.

For a future month, the forecast is based on the corresponding month from the previous year.

This approach provides a transparent and reproducible forecasting baseline.

### Forecast Outputs

The forecasting system produces:

- Forecast date
- Forecast demand/value
- Future monthly forecast values

The forecast outputs are used to support inventory planning and are visualized through the Power BI Forecast Dashboard.

---

## Backtest Result — WAPE vs Baseline

The deployed scoring service uses the seasonal-naive method as the forecasting baseline.

A validated WAPE comparison against a separate trained forecasting model was not calculated in the final deployed version.

Therefore, no unsupported WAPE value is reported.

The seasonal-naive baseline is retained because it is:

- Transparent
- Reproducible
- Easy to interpret
- Suitable as a baseline for future model comparison

A future version can compare machine-learning or advanced time-series models against this baseline using WAPE.

---

## Inventory Risk Scoring

FORESIGHT evaluates inventory conditions using demand and inventory-related metrics.

### Key Risk Metrics

- Risk Score
- Stock on Hand
- Reorder Point
- Target Stock
- Months of Stock
- Priority Score
- Recommended Order Quantity

### Stockout Risk

Stockout risk identifies products that may not have sufficient inventory to meet expected demand.

The analysis helps prioritize replenishment actions and reduce potential lost sales.

### Overstock Risk

Overstock analysis identifies products whose inventory coverage may exceed expected demand.

Months of stock and target inventory levels are used to identify products that may require inventory optimization.

---

## Replenishment Recommendations

FORESIGHT supports inventory replenishment decisions using demand and inventory metrics.

The system can help identify:

- Products requiring immediate replenishment
- Products approaching stockout conditions
- Products with excessive inventory coverage
- Recommended order quantities
- High-priority inventory items

These recommendations help inventory planners make more informed purchasing and allocation decisions.

---

## Power BI Dashboards

FORESIGHT includes an interactive Power BI reporting layer.

The dashboard contains the following analytical areas:

1. Executive Dashboard
2. Sales Analysis
3. Product Performance
4. Category Performance
5. Inventory Dashboard
6. Stockout Risk Dashboard
7. Overstock Dashboard
8. Promotion Dashboard
9. Seasonality Dashboard
10. Forecast Dashboard
11. Customer & Business Insights
12. Executive Recommendations

The dashboards provide KPI cards, charts, filters, slicers, and analytical views for business and operational decision-making.

---

## Technology Stack

### Programming and Data Analysis

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn

### Visualization and Business Intelligence

- Microsoft Power BI

### API

- FastAPI
- Uvicorn

### Development Tools

- Visual Studio Code
- Jupyter Notebook
- Git
- GitHub

### Deployment

- Render

---

## Project Workflow

The project workflow consists of:

1. Business understanding
2. Data collection
3. Data cleaning and preparation
4. Exploratory data analysis
5. Feature engineering
6. Demand forecasting
7. Inventory risk scoring
8. Replenishment recommendations
9. Power BI dashboard development
10. FastAPI scoring service development
11. API deployment
12. Business insights and recommendations

---

## Project Structure

```text
FORESIGHT/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│
├── src/
│   └── api.py
│
├── models/
│
├── dashboards/
│
├── reports/
│
├── output/
│
├── README.md
├── requirements.txt
├── render.yaml
└── .gitignore