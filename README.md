# Project FORESIGHT – AI-Powered Demand & Inventory Intelligence Platform

## Project Overview

Project FORESIGHT is an AI-powered demand forecasting and inventory intelligence platform designed to help businesses predict product demand, identify inventory risks, and make better replenishment decisions.

The platform analyzes historical retail transaction, inventory, product, store, customer, and promotion data to generate demand forecasts and actionable inventory recommendations.

The project combines data engineering, exploratory data analysis, feature engineering, machine learning, risk scoring, and interactive Power BI dashboards to provide a complete view of sales performance and inventory health.

## Business Problem

Retail businesses need to maintain the right level of inventory to meet customer demand without creating excessive stock. Poor demand forecasting can lead to stockouts, lost sales, excess inventory, and increased holding costs.

Project FORESIGHT addresses this problem by analyzing historical retail data to forecast future demand, identify stockout and overstock risks, and provide data-driven recommendations for inventory replenishment.

The system is designed to help decision-makers answer key business questions such as:

- Which products are likely to face stockout risk?
- Which products may be overstocked?
- How much inventory should be reordered?
- Which stores and products contribute the most to sales?
- How do promotions and sales channels affect demand?
- What are the expected demand and sales trends for 2026?

## Objectives

The main objectives of Project FORESIGHT are:

- Analyze historical retail sales and inventory data to identify important business trends and patterns.
- Build a demand forecasting system to estimate future product demand and sales.
- Identify stockout and overstock risks at SKU and store levels.
- Calculate inventory metrics such as stock on hand, reorder point, target stock, months of stock, and priority score.
- Generate recommended order quantities to support inventory replenishment decisions.
- Analyze the impact of promotions, sales channels, stores, products, and categories on business performance.
- Develop interactive Power BI dashboards for sales, product, category, inventory, forecasting, risk, promotion, and customer insights.
- Provide actionable business recommendations to improve inventory availability and operational efficiency.

## Dataset

Project FORESIGHT uses the Synthetic Retail Dataset – 10 Million Transactions, containing simulated retail sales and inventory information for the period 2022–2025.

The dataset includes approximately 10 million sales transactions across multiple stores, products, customers, sales channels, and promotional activities.

### Dataset Components

- `sales_transactions.csv` – Historical sales transactions, including date, receipt, store, SKU, customer, quantity, price, discount, promotion, and sales value.
- `inventory_snapshot.csv` – Inventory stock information.
- `sku_master.csv` – Product/SKU information.
- `store_master.csv` – Store information.
- `customer_master.csv` – Customer information.
- `promotions.csv` – Promotion-related information.
- `sku_inventory_flags.csv` – Inventory risk and anomaly indicators.

### Dataset Coverage

- **Period:** 2022–2025
- **Stores:** 30
- **SKUs:** 5,000
- **Customers:** 10,000
- **Sales Transactions:** Approximately 10 million

## Technology Stack

The following technologies and tools were used to develop Project FORESIGHT:

### Programming & Data Analysis
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn

### Data Processing
- CSV-based retail datasets
- Data cleaning and transformation
- Feature engineering
- Aggregation and time-series analysis

### Machine Learning
- Demand forecasting
- Trend-adjusted forecasting
- Inventory risk scoring
- Replenishment recommendation logic

### Visualization & Business Intelligence
- Microsoft Power BI
- Interactive dashboards
- KPI cards
- Filters and slicers
- Sales and inventory analytics

### Development Tools
- Visual Studio Code
- Jupyter Notebook
- Git
- GitHub

## Project Workflow

The FORESIGHT platform was developed through the following workflow:

1. **Business Understanding**
   Define the retail demand forecasting and inventory management requirements.

2. **Data Collection**
   Gather sales, inventory, SKU, store, customer, and promotion data.

3. **Data Cleaning & Preparation**
   Remove duplicates, handle data-quality issues, standardize fields, and prepare the datasets for analysis.

4. **Exploratory Data Analysis**
   Analyze sales trends, product performance, store performance, customer behavior, promotions, and inventory patterns.

5. **Feature Engineering**
   Create relevant sales, demand, inventory, time-based, promotion, and risk-related features.

6. **Demand Forecasting**
   Develop forecasting outputs to estimate future demand and sales for 2026.

7. **Inventory Risk Scoring**
   Identify stockout and overstock risks using inventory and demand-related metrics.

8. **Replenishment Recommendations**
   Generate reorder points, target stock levels, priority scores, and recommended order quantities.

9. **Dashboard Development**
   Build interactive Power BI dashboards for business and operational analysis.

10. **Business Insights & Recommendations**
    Convert analytical results into actionable recommendations for inventory and sales planning.

    ## Data Preparation

The raw retail transaction data was cleaned and prepared before performing analysis and modeling.

### Data Cleaning Steps

- Loaded the raw sales transaction dataset into Python.
- Checked the dataset structure, data types, missing values, and duplicate records.
- Removed duplicate transactions.
- Standardized date and numerical fields.
- Validated quantity, unit price, discount, and total sales values.
- Checked for invalid or inconsistent records.
- Created a cleaned sales transaction dataset for further analysis.
- Integrated relevant sales, inventory, SKU, store, customer, and promotion information.

### Cleaned Sales Dataset

The cleaned sales transaction dataset contains approximately **9.96 million records** after removing duplicate transactions from the original dataset.

The cleaned data was used as the primary source for exploratory analysis, feature engineering, forecasting, risk analysis, and Power BI reporting.

## Exploratory Data Analysis

Exploratory Data Analysis (EDA) was performed to understand sales, customer, product, store, channel, promotion, and inventory patterns in the dataset.

### Key Areas Analyzed

- Overall sales revenue and quantity sold.
- Yearly and daily sales trends.
- Sales performance across stores.
- SKU-level sales and quantity performance.
- Category-level performance.
- Sales performance by channel.
- Promotional transaction patterns.
- Customer and business insights.
- Inventory levels and stock availability.
- Stockout and overstock indicators.
- Risk scores across stores and SKUs.

The EDA results were used to identify important business patterns and support the development of forecasting and inventory risk models.

The findings were also incorporated into the interactive Power BI dashboards developed as part of Project FORESIGHT.

## Feature Engineering

Feature engineering was performed to transform the cleaned retail data into meaningful variables for demand forecasting and inventory risk analysis.

### Key Features Created

- Date-based features such as year, month, and day.
- Aggregated sales and quantity metrics.
- SKU-level demand features.
- Store-level sales and demand features.
- Average monthly demand.
- Stock on hand.
- Months of stock.
- Reorder point.
- Target stock level.
- Risk score.
- Priority score.
- Recommended order quantity.
- Promotion-related features.
- Sales channel indicators.

These engineered features provide the foundation for forecasting future demand and generating inventory management recommendations.

## Demand Forecasting

The demand forecasting component of Project FORESIGHT is designed to estimate future sales demand and support inventory planning.

Historical sales data from 2022–2025 was analyzed to identify demand patterns and trends. The forecasting output was generated for 2026 and incorporated into the Power BI Forecast Dashboard.

### Forecast Outputs

- Forecast date
- Forecast total value
- Trend-adjusted forecast

The forecast results help the business anticipate future demand and make informed inventory replenishment decisions.

The forecast outputs are visualized through interactive Power BI dashboards, allowing users to analyze expected demand trends and compare forecasting results across the planning period.

## Inventory Risk Scoring

The inventory risk component evaluates SKU and store-level inventory conditions to identify potential stockout and overstock situations.

The system combines inventory availability, demand, reorder requirements, and risk-related metrics to prioritize products that require attention.

### Key Risk Metrics

- Risk Score
- Stock on Hand
- Reorder Point
- Target Stock
- Months of Stock
- Priority Score
- Recommended Order Quantity

### Stockout Risk

Stockout risk analysis identifies SKUs that may not have sufficient inventory to meet expected demand. The analysis helps prioritize replenishment actions and reduce the possibility of lost sales.

### Overstock Risk

Overstock analysis identifies products with inventory levels that may exceed expected demand. Months of stock and target inventory levels are used to highlight products that may require inventory optimization.

The resulting risk metrics are presented through interactive Power BI dashboards to support inventory planning and decision-making.

## Power BI Dashboards

An interactive Power BI reporting layer was developed to provide business and operational insights from the FORESIGHT analytics pipeline.

The dashboard includes the following analytical areas:

1. **Executive Dashboard** – Overall business performance and key KPIs.
2. **Sales Analysis** – Sales revenue, quantity, stores, channels, and order performance.
3. **Product Performance** – SKU-level sales and quantity analysis.
4. **Category Performance** – Category, SKU, date, and channel performance.
5. **Inventory Dashboard** – Stock levels, target stock, demand, and inventory coverage.
6. **Stockout Risk Dashboard** – Risk scores, reorder points, priority scores, and recommended order quantities.
7. **Overstock Dashboard** – Months of stock, stock levels, and target inventory analysis.
8. **Promotion Dashboard** – Promotion rates, promotional sales, and promotion transactions.
9. **Seasonality Dashboard** – Seasonal demand and sales patterns.
10. **Forecast Dashboard** – 2026 forecast and trend-adjusted forecast analysis.
11. **Customer & Business Insights** – Customer and overall business performance insights.
12. **Executive Recommendations** – Key findings and recommended business actions.

The dashboards include interactive filters, KPIs, and visualizations that allow users to explore the data from different business perspectives.

## Key Business Insights

The analysis and dashboards provide several important business insights:

- Sales performance can be analyzed across different years, stores, SKUs, categories, and sales channels.
- High-performing SKUs can be identified using sales revenue and quantity sold.
- Store-level analysis helps identify locations with stronger or weaker sales performance.
- Promotional transactions can be analyzed to understand promotion activity across channels and over time.
- Inventory analysis helps identify products with low stock coverage and potential stockout risk.
- Products with high months of stock can be identified as potential overstock candidates.
- Risk scores and priority scores help identify SKUs that require immediate inventory attention.
- Recommended order quantities support data-driven replenishment decisions.
- Demand forecasting provides a forward-looking view of expected sales and inventory requirements.
- Interactive dashboards allow business users to explore these insights without directly working with the underlying raw datasets.

## Business Recommendations

Based on the analysis and forecasting results, the following actions are recommended:

- Prioritize replenishment for SKUs with high stockout risk and high priority scores.
- Use reorder points and recommended order quantities to support inventory replenishment planning.
- Monitor products with low months of stock to reduce the possibility of stockouts.
- Review products with high months of stock to reduce excess inventory and holding costs.
- Use demand forecasts to plan inventory before periods of expected higher demand.
- Monitor store-level and SKU-level sales performance to improve inventory allocation.
- Evaluate promotional activity across channels to understand its relationship with sales performance.
- Regularly monitor inventory risk scores and update replenishment decisions as demand patterns change.
- Use the Power BI dashboards as a centralized reporting and decision-support tool for inventory and sales planning.

## Project Structure

```text
FORESIGHT/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_feature_engineering.ipynb
│   └── 04_forecasting.ipynb
│
├── src/
│   ├── data_processing/
│   ├── features/
│   ├── forecasting/
│   └── risk_scoring/
│
├── models/
│
├── dashboards/
│
├── reports/
│
├── README.md
├── requirements.txt
└── .gitignore

## How to Run the Project

### 1. Clone or download the project

Download the FORESIGHT project repository to your local machine.

### 2. Create and activate a virtual environment

```bash
python -m venv .venv

## Conclusion

Project FORESIGHT provides an end-to-end demand forecasting and inventory intelligence solution for retail businesses.

The platform combines data analysis, forecasting, inventory risk scoring, replenishment recommendations, and interactive Power BI dashboards to support better business decisions.

By identifying demand trends, stockout risks, overstock conditions, and recommended inventory actions, FORESIGHT helps businesses improve inventory availability, reduce excess stock, and make data-driven planning decisions.

The project demonstrates how data analytics and machine learning can be applied to transform retail data into practical business intelligence.