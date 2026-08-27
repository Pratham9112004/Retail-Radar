# RetailRadar

## Project Overview
This project is an end-to-end data analytics portfolio piece demonstrating core competencies in Data Sourcing, SQL Cohort Analysis, Statistical A/B Testing (Python), and Data Visualization (Power BI). 

Acting as a Senior Business Analyst, this analysis dives into the customer lifecycle and conversion metrics of an e-commerce platform to extract actionable business insights.

## Tech Stack
- **Database / Querying:** PostgreSQL (Complex CTEs, Window Functions, Date/Time manipulation)
- **Statistical Analysis:** Python (`pandas`, `scipy.stats`, `numpy`)
- **Data Visualization:** Power BI (Matrix Heatmaps, DAX, Interactive Dashboards)

## Project Architecture
```text
Project_Root/
├── data/                    # Ignored in git (Raw Olist CSVs and Processed output)
├── sql/                     # PostgreSQL queries for Cohort Analysis
├── scripts/                 # Python scripts for data generation & A/B Testing
├── dashboards/              # Power BI Dashboards
└── docs/                    # Step-by-step setup guides
```

## Key Analyses

### 1. SQL Cohort Analysis (Customer Retention)
- Extracted purchase timestamps from the **Olist E-Commerce dataset**.
- Grouped customers by their first purchase month (Cohort).
- Calculated month-over-month retention rates to visualize drop-off curves and churn.

### 2. Python A/B Testing (Conversion Uplift)
- Evaluated the performance of a new "1-Click Checkout" feature vs. a Standard Checkout.
- Conducted a **Chi-Square Test for Independence** using `scipy.stats` to prove statistical significance (p < 0.05).
- Translated the statistical output into a clear business recommendation.

### 3. Power BI Executive Dashboard
- Built a dynamic **Retention Heatmap Matrix** to instantly identify weak cohorts.
- Created visuals for Customer Lifetime Value (CLTV) proxy and A/B test results.
