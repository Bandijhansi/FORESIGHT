# Project FORESIGHT – AI-Powered Demand & Inventory Intelligence Platform
## 1. Introduction

Project FORESIGHT is an AI-powered demand forecasting and inventory intelligence platform developed to help retail businesses make data-driven decisions about sales and inventory management.

The project analyzes large-scale retail transaction, inventory, product, store, customer, and promotion data to understand historical business performance and identify important patterns.

Using data analytics, feature engineering, forecasting techniques, inventory risk scoring, and business intelligence dashboards, the system provides insights into future demand, stockout risk, overstock conditions, and inventory replenishment requirements.

The final solution combines analytical processing with interactive Power BI dashboards to provide decision-makers with a centralized view of sales performance, inventory health, demand forecasts, and recommended business actions.
## 2. Problem Statement

Retail businesses generate large volumes of sales and inventory data, but analyzing this information effectively can be challenging. Inaccurate demand estimation can result in insufficient inventory, stockouts, lost sales, and poor customer satisfaction. On the other hand, excessive inventory can increase holding costs and reduce operational efficiency.

Traditional reporting methods often focus on historical performance without providing sufficient forward-looking insights for inventory planning.

Project FORESIGHT addresses this problem by developing a data-driven platform that analyzes historical retail data, forecasts future demand, identifies stockout and overstock risks, and recommends appropriate inventory actions.

The system aims to transform raw retail data into actionable insights that support better sales analysis, demand planning, inventory management, and business decision-making.
## 3. Project Objectives

The main objectives of Project FORESIGHT are:

1. Analyze historical retail sales and inventory data to understand business performance and demand patterns.
2. Perform data cleaning and exploratory data analysis on large-scale retail transaction data.
3. Engineer meaningful features for demand forecasting and inventory analysis.
4. Develop a demand forecasting solution to estimate future sales and demand.
5. Identify SKU-level and store-level stockout and overstock risks.
6. Calculate important inventory metrics such as reorder point, target stock, months of stock, and priority score.
7. Generate recommended order quantities to support inventory replenishment.
8. Analyze the impact of products, categories, stores, sales channels, and promotions on business performance.
9. Develop interactive Power BI dashboards for monitoring sales, inventory, forecasting, and risk.
10. Provide actionable business insights and recommendations for improved inventory and sales planning.
## 4. Dataset Description

Project FORESIGHT uses the Synthetic Retail Dataset – 10 Million Transactions. The dataset contains simulated retail transaction and inventory data covering the period from 2022 to 2025.

The dataset represents a retail environment containing multiple stores, products, customers, sales channels, and promotional activities. It provides sufficient information to analyze historical sales patterns, inventory conditions, and demand behavior.

### 4.1 Dataset Components

| File | Description |
|---|---|
| `sales_transactions.csv` | Historical sales transaction data including date, receipt, store, SKU, customer, quantity, price, discount, promotion, and sales value. |
| `inventory_snapshot.csv` | Inventory stock information for products and stores. |
| `sku_master.csv` | Master information about products/SKUs. |
| `store_master.csv` | Master information about stores. |
| `customer_master.csv` | Customer master information. |
| `promotions.csv` | Promotion-related information. |
| `sku_inventory_flags.csv` | SKU-level inventory risk and anomaly indicators. |

### 4.2 Dataset Coverage

- **Time Period:** 2022–2025
- **Stores:** 30
- **SKUs:** 5,000
- **Customers:** 10,000
- **Sales Transactions:** Approximately 10 million
## 5. Data Cleaning and Preparation

The raw retail transaction data was processed and cleaned before performing analysis and forecasting. The objective of this stage was to improve data quality and prepare a reliable dataset for downstream analytics.

### 5.1 Data Cleaning Steps

The following preprocessing activities were performed:

- Loaded the raw sales transaction data into Python.
- Examined the dataset structure, columns, data types, and basic statistics.
- Checked for missing and invalid values.
- Identified and removed duplicate transactions.
- Validated numerical fields such as quantity, unit price, discount percentage, and total sales value.
- Standardized date-related fields for time-based analysis.
- Checked the consistency of transaction and reference data.
- Saved the cleaned transaction data as a processed dataset.

### 5.2 Cleaning Results

The original sales transaction dataset contained approximately **9.97 million records**.

After removing duplicate records, approximately **9.96 million clean transaction records** remained.

The cleaned dataset was then used for exploratory data analysis, feature engineering, forecasting, inventory risk analysis, and Power BI reporting.
## 6. Exploratory Data Analysis

Exploratory Data Analysis (EDA) was performed to understand the characteristics of the retail data and identify important sales, customer, product, store, promotion, and inventory patterns.

### 6.1 Sales Analysis

The analysis examined:

- Total sales revenue.
- Total quantity sold.
- Sales trends by year and date.
- Sales performance by store.
- Sales performance by SKU.
- Sales performance by sales channel.
- Order and transaction patterns.

### 6.2 Product and Category Analysis

Product-level analysis was performed to identify high-performing and low-performing SKUs using sales revenue and quantity sold.

Category-level analysis was used to compare sales performance and demand across different product categories.

### 6.3 Promotion Analysis

Promotional activity was analyzed using:

- Promotion rate.
- Promotional sales.
- Promotional transactions.
- Promotion performance by channel.
- Promotion activity over time.

### 6.4 Inventory Analysis

Inventory-related analysis focused on:

- Stock on hand.
- Target stock.
- Average monthly demand.
- Months of stock.
- Reorder points.
- Inventory risk scores.

The EDA findings were used to identify important patterns and guide the feature engineering, forecasting, and inventory risk analysis stages.
## 7. Feature Engineering

Feature engineering was performed to transform the cleaned retail data into meaningful analytical variables required for forecasting and inventory risk analysis.

### 7.1 Time-Based Features

Date-related features were derived to capture temporal demand patterns, including:

- Year
- Month
- Day
- Date-based aggregations

### 7.2 Sales and Demand Features

Sales and demand-related features were created using historical transaction data, including:

- Total sales
- Total quantity sold
- SKU-level demand
- Store-level demand
- Average monthly demand
- Historical sales trends

### 7.3 Inventory Features

Inventory-related features were used to evaluate stock availability and replenishment requirements:

- Stock on hand
- Target stock
- Months of stock
- Reorder point
- Recommended order quantity

### 7.4 Risk Features

Additional metrics were developed to prioritize inventory actions:

- Risk score
- Priority score
- Stockout risk indicators
- Overstock indicators

These engineered features were subsequently used for demand forecasting, inventory risk analysis, replenishment recommendations, and Power BI visualization.
## 8. Demand Forecasting

The demand forecasting component was developed to estimate future sales demand based on historical retail data.

Historical sales information from 2022–2025 was analyzed to identify trends and demand patterns. The forecasting process produces estimates for the 2026 planning period.

### 8.1 Forecasting Process

The forecasting workflow includes:

1. Aggregating historical sales data into an appropriate time-based format.
2. Analyzing historical demand trends.
3. Preparing forecasting features from the processed data.
4. Generating future demand and sales estimates.
5. Applying trend adjustments where required.
6. Producing forecast outputs for 2026.
7. Visualizing the forecast results through Power BI.

### 8.2 Forecast Outputs

The forecasting component produces the following key outputs:

- Forecast Date
- Forecast Total Value
- Trend-Adjusted Forecast

These outputs provide a forward-looking view of expected sales and demand and support inventory planning and replenishment decisions.
## 9. Inventory Risk Scoring

The inventory risk scoring component was developed to identify products that may require inventory management attention.

The system evaluates inventory availability and demand-related metrics to identify potential stockout and overstock situations and to prioritize replenishment actions.

### 9.1 Key Inventory Metrics

The analysis includes:

- **Stock on Hand** – Current available inventory.
- **Average Monthly Demand** – Estimated average demand for a product.
- **Months of Stock** – Estimated inventory coverage based on available stock and demand.
- **Reorder Point** – Inventory level at which replenishment should be considered.
- **Target Stock** – Desired inventory level for maintaining sufficient availability.
- **Risk Score** – Indicator of the potential inventory risk associated with a SKU.
- **Priority Score** – Metric used to prioritize inventory actions.
- **Recommended Order Quantity** – Suggested quantity for replenishment.

### 9.2 Stockout Risk

Stockout risk analysis identifies SKUs where available inventory may be insufficient to meet expected demand.

The risk analysis helps the business prioritize products requiring replenishment and reduce potential lost sales caused by insufficient stock.

### 9.3 Overstock Risk

Overstock analysis identifies SKUs with relatively high inventory coverage compared with expected demand.

Metrics such as months of stock, stock on hand, and target stock are used to identify products that may require inventory optimization.

### 9.4 Replenishment Recommendation

The risk analysis produces recommended order quantities to support inventory replenishment decisions. These recommendations can help maintain adequate stock levels while reducing unnecessary excess inventory.
## 10. Power BI Dashboard Implementation

Microsoft Power BI was used to develop an interactive business intelligence layer for Project FORESIGHT.

The dashboards transform the analytical outputs into visual insights that can be used by business and inventory decision-makers.

### 10.1 Dashboard Pages

The Power BI report contains the following major analytical pages:

1. **Executive Dashboard** – Provides an overall view of business performance using key performance indicators and summary visuals.
2. **Sales Analysis Dashboard** – Analyzes sales revenue, quantity sold, orders, stores, and sales channels.
3. **Product Performance Dashboard** – Provides SKU-level sales and quantity performance.
4. **Category Performance Dashboard** – Analyzes category, SKU, date, and channel performance.
5. **Inventory Dashboard** – Monitors stock on hand, target stock, demand, and inventory coverage.
6. **Stockout Risk Dashboard** – Identifies stockout risks and supports replenishment prioritization.
7. **Overstock Dashboard** – Analyzes months of stock and potential excess inventory.
8. **Promotion Dashboard** – Evaluates promotion rates, promotional sales, and promotional transactions.
9. **Seasonality Dashboard** – Analyzes seasonal patterns in sales and demand.
10. **Forecast Dashboard** – Displays 2026 demand and sales forecast results.
11. **Customer & Business Insights Dashboard** – Provides customer and broader business analysis.
12. **Executive Recommendations Dashboard** – Summarizes important findings and recommended business actions.

### 10.2 Interactive Features

The Power BI report includes:

- KPI cards
- Interactive charts
- Slicers and filters
- SKU-level analysis
- Store-level analysis
- Channel-level analysis
- Time-based analysis
- Inventory risk analysis
- Forecast visualization

The published Power BI report provides an interactive interface for exploring sales performance, inventory health, demand forecasts, and risk indicators.
## 11. Key Results and Insights

The analysis performed in Project FORESIGHT provides a comprehensive view of retail sales and inventory performance.

### 11.1 Sales Performance

The system enables analysis of sales revenue and quantity sold across different years, stores, SKUs, categories, and sales channels.

This helps identify high-performing products and stores and provides visibility into changes in sales performance over time.

### 11.2 Product Performance

SKU-level analysis provides visibility into products that contribute significantly to sales and product demand.

This information can support better product-level inventory allocation and replenishment planning.

### 11.3 Inventory Health

Inventory analysis provides visibility into current stock levels, target stock, average demand, and months of stock.

These metrics help identify products with insufficient inventory as well as products that may have excessive inventory coverage.

### 11.4 Stockout Risk

Risk scoring helps identify SKUs and stores that may require immediate attention because of potential inventory shortages.

Priority scores and recommended order quantities help convert risk analysis into actionable replenishment decisions.

### 11.5 Overstock Risk

Months-of-stock analysis helps identify products where inventory coverage may be higher than expected demand.

This can support inventory optimization and reduce unnecessary holding of excess stock.

### 11.6 Promotion Performance

Promotion analysis provides visibility into promotion rates, promotional transactions, sales generated through promotions, and promotion activity across different channels.

### 11.7 Forecasting

The forecasting component provides a forward-looking view of expected demand and sales for 2026.

These forecasts can support proactive inventory planning and help businesses prepare for expected changes in demand.
## 12. Business Recommendations

Based on the analytical, forecasting, and inventory risk results, the following recommendations can be considered:

1. **Prioritize High-Risk SKUs**
   Focus replenishment efforts on products with high risk scores and priority scores.

2. **Use Reorder Points for Inventory Planning**
   Monitor reorder points to trigger replenishment before inventory becomes critically low.

3. **Optimize Stock Levels**
   Compare stock on hand with target stock to maintain appropriate inventory levels.

4. **Monitor Months of Stock**
   Review products with low months of stock for potential stockout risk and products with high months of stock for possible overstock conditions.

5. **Use Recommended Order Quantities**
   Use recommended order quantities as a decision-support measure when planning inventory replenishment.

6. **Use Demand Forecasts for Planning**
   Incorporate 2026 forecast results into purchasing and inventory planning decisions.

7. **Improve Inventory Allocation**
   Use SKU and store-level sales performance to support better allocation of inventory across locations.

8. **Monitor Promotional Performance**
   Evaluate promotional activity and its relationship with sales and transaction performance across channels.

9. **Continuously Monitor Risk**
   Regularly refresh sales and inventory data so that risk scores and replenishment recommendations remain relevant.
   ## 13. Conclusion

Project FORESIGHT demonstrates an end-to-end approach to retail demand forecasting and inventory intelligence using data analytics, forecasting techniques, inventory risk analysis, and business intelligence.

The project processes large-scale retail transaction data to identify sales and inventory patterns, generate future demand forecasts, evaluate stockout and overstock risks, and produce replenishment recommendations.

The integration of these analytical outputs into interactive Power BI dashboards provides a centralized platform for monitoring business performance and inventory health.

The solution can help decision-makers move from reactive inventory management toward a more proactive and data-driven approach. By combining historical analysis, forecasting, risk scoring, and actionable recommendations, Project FORESIGHT provides a practical foundation for improving inventory availability, reducing excess stock, and supporting better retail planning.