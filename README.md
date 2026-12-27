# Retail Sales & Customer Analytics

An end-to-end Data Analytics project that transforms raw retail transaction data into actionable business insights using **Python, SQL, Statistics, and Power BI**.

## 1. Project Overview

This project analyzes retail sales data to understand business performance, customer purchasing behavior, product profitability, regional performance, and discount effectiveness.

The objective is to identify meaningful business patterns and provide data-driven recommendations.

### Project Highlights

- Analyzed 117,049 raw transaction records.
- Cleaned and validated the data to obtain 108,045 records.
- Performed Exploratory Data Analysis (EDA) using Python.
- Conducted statistical analysis and hypothesis testing.
- Implemented RFM customer segmentation.
- Created a SQLite database with 5 relational tables.
- Wrote 21 SQL queries, including advanced queries.
- Developed a one-page interactive Power BI Executive Overview dashboard.

## 2. Business Problem

The analysis focuses on answering these business questions:

1. How are revenue and profit performing over time?
2. Which product categories generate the most revenue?
3. Which categories have the highest profit margins?
4. Who are the most valuable customers?
5. Which customer segments contribute the most revenue?
6. Which regions perform best?
7. How does customer purchasing behavior change?
8. Do discounts improve sales and profitability?
9. Which products generate high sales but low profit?
10. What actions can management take to improve performance?

## 3. Dataset

The project uses a synthetic retail transaction dataset designed to represent realistic business scenarios.

| Metric | Value |
|---|---:|
| Raw records | 117,049 |
| Cleaned records | 108,045 |
| Orders | 33,209 |
| Customers | 1,648 |
| Products | 101 |
| Regions | 4 |
| Cities | 25 |

The dataset contains order details, customer information, product categories, quantities, prices, discounts, sales, costs, profits, locations, and payment methods.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data cleaning and analysis |
| Pandas & NumPy | Data manipulation |
| Matplotlib & Seaborn | Data visualization |
| SciPy & StatsModels | Statistical analysis |
| SQL | Business analysis |
| SQLite | Relational database |
| Power BI | Interactive dashboard |
| DAX | Dashboard calculations |
| Google Colab | Python development environment |

## 5. Data Cleaning and Preprocessing

The raw dataset contained missing values, duplicate records, invalid dates, inconsistent categories, and incorrect prices.

The following operations were performed:

- Identified and handled missing values.
- Removed duplicate records.
- Detected and handled invalid dates.
- Removed records with negative quantities.
- Corrected inconsistent category names.
- Recalculated incorrect price values.
- Handled missing Age and City values.
- Excluded non-completed orders from revenue analysis.
- Created additional analytical features.

### Feature Engineering

Created features including:

- Order Year
- Order Month
- Order Day
- Day of Week
- Age Group
- Discount Band
- Revenue

## 6. Exploratory Data Analysis (EDA)

Performed exploratory analysis to understand:

- Monthly and yearly sales trends.
- Revenue and profit by category.
- Regional sales performance.
- Customer purchasing behavior.
- Top-performing products.
- Discount and profitability relationships.
- Seasonal purchasing patterns.

Created 16 visualizations to identify trends and patterns in the dataset.

### Key EDA Findings

- Revenue increased by 22.1% between 2021 and 2024.
- December was the peak sales month, generating approximately 2.4 times July revenue.
- Technology contributed 38% of revenue but had a 12.4% profit margin.
- Home & Lifestyle had the highest category profit margin at 35.5%.
- The top 25% of customers contributed approximately 74% of revenue.
- New customer acquisition declined from 1,312 in 2021 to 66 in 2024.

## 7. Statistical Analysis

Statistical methods were applied to validate business observations.

### Techniques Used

- Welch's t-test
- One-way ANOVA
- Pearson correlation

### Key Results

| Analysis | Result | Interpretation |
|---|---|---|
| Discounted vs non-discounted margin | 38.4% vs 25.3% | Discounted orders had lower margins |
| Discount vs quantity | r = 0.004, p = 0.19 | No significant relationship |
| Discount vs profit | r = -0.324, p < 0.001 | Negative relationship |
| Margin by category | p < 0.001 | Significant category differences |
| Spend by customer segment | p < 0.001 | Significant segment differences |

The analysis indicates that excessive discounts can reduce profitability without necessarily increasing sales volume.

## 8. RFM Customer Segmentation

RFM analysis was implemented using three metrics:

- **Recency:** How recently a customer purchased.
- **Frequency:** How often a customer purchased.
- **Monetary:** How much a customer spent.

Customers were scored using quintiles and grouped into business segments.

### Customer Segments

- Champions
- Loyal Customers
- Potential Loyalists
- Promising
- At Risk
- Can't Lose
- Lost
- Other

### Key Findings

- Champions contributed approximately $47.1M in revenue.
- Loyal Customers contributed approximately $8.0M.
- Champions and Loyal Customers together contributed approximately 80% of revenue.
- 123 At Risk and Can't Lose customers represented approximately $4.0M in revenue.

## 9. SQL Analysis

A SQLite relational database was created with five tables:

1. Customers
2. Products
3. Locations
4. Orders
5. Order Items

### SQL Queries

A total of 21 SQL queries were implemented:

- 13 basic business analysis queries.
- 8 advanced SQL queries.

### SQL Concepts Used

- SELECT, WHERE, ORDER BY
- GROUP BY and HAVING
- INNER JOIN and LEFT JOIN
- Aggregate functions
- Subqueries
- Common Table Expressions (CTEs)
- Window functions
- Ranking functions
- Running totals
- LAG functions
- Pareto analysis

### Sample SQL Findings

- Total Revenue: $68,905,247
- Total Profit: $16,396,834
- Overall Profit Margin: 23.8%
- Top 10 customers contributed 7.55% of revenue.
- Top 20% of products contributed 54.6% of revenue.

## 10. Power BI Dashboard

Developed a one-page interactive **Executive Overview Dashboard** using Power BI.

![Power BI Executive Overview Dashboard](powerbi_dashboard.png)

### Dashboard Components

| Component | Description |
|---|---|
| Revenue KPI | Total revenue |
| Profit KPI | Total profit |
| Orders KPI | Total orders |
| Customers KPI | Total customers |
| AOV KPI | Average Order Value |
| Profit Margin KPI | Overall profit margin |
| Monthly Trends | Monthly revenue and profit |
| Category Analysis | Revenue and profit by category |
| Regional Analysis | Revenue by region |
| Customer Analysis | Customer segment performance |
| Product Analysis | Top 10 products by revenue |
| Payment Analysis | Revenue by payment method |
| Year Slicer | Interactive year filtering |

## 11. Key Business Insights

1. Revenue increased over the analyzed period, but customer acquisition declined.
2. A relatively small group of customers contributed a large share of total revenue.
3. Higher discounts were associated with lower profit margins.
4. Technology generated a high share of revenue but had a comparatively low margin.
5. December showed strong seasonal demand.
6. Customer retention is an important business priority.

## 12. Business Recommendations

Based on the analysis, the following recommendations were identified:

- Control excessive discounts to protect profit margins.
- Focus on retaining high-value customers.
- Develop win-back campaigns for inactive customers.
- Improve profitability