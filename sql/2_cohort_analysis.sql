/* 
Phase 2: SQL Cohort Analysis (PostgreSQL)

Objective: Calculate month-over-month customer retention.
Dataset: Olist E-commerce Dataset (orders and customers tables).
Note: `customer_id` in Olist is a token for each order. `customer_unique_id` is the actual user.
*/

WITH 
-- 1. Get the purchase month for every order and join with customer_unique_id
order_activity AS (
    SELECT 
        c.customer_unique_id,
        o.order_id,
        DATE_TRUNC('month', o.order_purchase_timestamp)::DATE AS activity_month
    FROM 
        orders o
    JOIN 
        customers c ON o.customer_id = c.customer_id
    WHERE 
        o.order_status = 'delivered'
),

-- 2. Find the first purchase month (cohort) for each customer
first_purchase AS (
    SELECT 
        customer_unique_id,
        MIN(activity_month) AS cohort_month
    FROM 
        order_activity
    GROUP BY 
        1
),

-- 3. Calculate the month index (months since first purchase) for each activity
cohort_data AS (
    SELECT 
        oa.customer_unique_id,
        fp.cohort_month,
        oa.activity_month,
        -- Calculate the difference in months
        (EXTRACT(YEAR FROM oa.activity_month) - EXTRACT(YEAR FROM fp.cohort_month)) * 12 +
        (EXTRACT(MONTH FROM oa.activity_month) - EXTRACT(MONTH FROM fp.cohort_month)) AS cohort_index
    FROM 
        order_activity oa
    JOIN 
        first_purchase fp ON oa.customer_unique_id = fp.customer_unique_id
),

-- 4. Group by cohort month and month index to get the number of active users
cohort_sizes AS (
    SELECT 
        cohort_month,
        cohort_index,
        COUNT(DISTINCT customer_unique_id) AS active_users
    FROM 
        cohort_data
    GROUP BY 
        1, 2
),

-- 5. Calculate retention percentages
cohort_retention AS (
    SELECT 
        cs.cohort_month,
        cs.cohort_index,
        cs.active_users,
        FIRST_VALUE(cs.active_users) OVER (PARTITION BY cs.cohort_month ORDER BY cs.cohort_index) AS cohort_size,
        -- Calculate the retention rate as a percentage
        ROUND(
            cs.active_users::NUMERIC / FIRST_VALUE(cs.active_users) OVER (PARTITION BY cs.cohort_month ORDER BY cs.cohort_index) * 100, 
            2
        ) AS retention_rate_pct
    FROM 
        cohort_sizes cs
)

-- 6. Final output: Pivot the data to view it like a heatmap in Power BI
-- In Power BI, we will import this flat structure and use a Matrix visual.
SELECT 
    cohort_month,
    cohort_size,
    cohort_index,
    active_users,
    retention_rate_pct
FROM 
    cohort_retention
ORDER BY 
    cohort_month, 
    cohort_index;
