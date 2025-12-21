-- Example SQL Queries for Hybrid Analytics
-- These queries demonstrate querying internal Redshift tables and external S3 data via Spectrum

-- ============================================================================
-- PART 1: Internal Table Queries
-- ============================================================================

-- Query 1: Get customer statistics from internal table
SELECT 
    customer_segment,
    COUNT(*) as customer_count,
    COUNT(DISTINCT country) as countries
FROM analytics.customers
GROUP BY customer_segment
ORDER BY customer_count DESC;

-- Query 2: Get product catalog summary
SELECT 
    category,
    COUNT(*) as product_count,
    AVG(price) as avg_price,
    MIN(price) as min_price,
    MAX(price) as max_price
FROM analytics.products
GROUP BY category
ORDER BY product_count DESC;

-- ============================================================================
-- PART 2: External Table Queries (Spectrum)
-- ============================================================================

-- Query 3: Count total historical sales
SELECT COUNT(*) as total_historical_sales
FROM spectrum_schema.historical_sales;

-- Query 4: Get historical sales by year
SELECT 
    EXTRACT(YEAR FROM transaction_date) as year,
    COUNT(*) as transaction_count,
    SUM(amount) as total_revenue
FROM spectrum_schema.historical_sales
GROUP BY 1
ORDER BY 1;

-- Query 5: Query partitioned external data (efficient with partition pruning)
SELECT 
    COUNT(*) as transactions,
    SUM(amount) as revenue
FROM spectrum_schema.sales_partitioned
WHERE year = 2023 AND month = 12;

-- ============================================================================
-- PART 3: Hybrid Queries (Joining Internal and External Tables)
-- ============================================================================

-- Query 6: Join customers with historical sales
SELECT 
    c.customer_name,
    c.customer_segment,
    COUNT(s.transaction_id) as total_purchases,
    SUM(s.amount) as total_spent
FROM analytics.customers c
JOIN spectrum_schema.historical_sales s ON c.customer_id = s.customer_id
WHERE s.transaction_date >= '2023-01-01'
GROUP BY c.customer_name, c.customer_segment
ORDER BY total_spent DESC
LIMIT 100;

-- Query 7: Product sales analysis (hybrid query)
SELECT 
    p.product_name,
    p.category,
    p.brand,
    COUNT(s.transaction_id) as units_sold,
    SUM(s.amount) as revenue
FROM analytics.products p
JOIN spectrum_schema.historical_sales s ON p.product_id = s.product_id
WHERE s.transaction_date BETWEEN '2023-01-01' AND '2023-12-31'
GROUP BY p.product_name, p.category, p.brand
ORDER BY revenue DESC
LIMIT 50;

-- Query 8: Customer lifetime value (combining all data)
WITH customer_purchases AS (
    SELECT 
        customer_id,
        SUM(amount) as total_spent,
        COUNT(transaction_id) as purchase_count,
        MIN(transaction_date) as first_purchase,
        MAX(transaction_date) as last_purchase
    FROM spectrum_schema.historical_sales
    GROUP BY customer_id
)
SELECT 
    c.customer_name,
    c.customer_segment,
    c.country,
    cp.total_spent,
    cp.purchase_count,
    cp.first_purchase,
    cp.last_purchase,
    DATEDIFF(day, cp.first_purchase, cp.last_purchase) as customer_lifetime_days
FROM analytics.customers c
JOIN customer_purchases cp ON c.customer_id = cp.customer_id
WHERE cp.total_spent > 1000
ORDER BY cp.total_spent DESC
LIMIT 100;

-- ============================================================================
-- PART 4: Advanced Analytics
-- ============================================================================

-- Query 9: Monthly revenue trend with moving average
SELECT 
    DATE_TRUNC('month', transaction_date) as month,
    SUM(amount) as monthly_revenue,
    AVG(SUM(amount)) OVER (
        ORDER BY DATE_TRUNC('month', transaction_date)
        ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ) as moving_avg_3month
FROM spectrum_schema.historical_sales
WHERE transaction_date >= '2022-01-01'
GROUP BY 1
ORDER BY 1;

-- Query 10: Customer segmentation by RFM (Recency, Frequency, Monetary)
WITH rfm_data AS (
    SELECT 
        customer_id,
        DATEDIFF(day, MAX(transaction_date), CURRENT_DATE) as recency,
        COUNT(transaction_id) as frequency,
        SUM(amount) as monetary
    FROM spectrum_schema.historical_sales
    WHERE transaction_date >= DATEADD(year, -1, CURRENT_DATE)
    GROUP BY customer_id
),
rfm_scores AS (
    SELECT 
        customer_id,
        recency,
        frequency,
        monetary,
        NTILE(5) OVER (ORDER BY recency DESC) as r_score,
        NTILE(5) OVER (ORDER BY frequency) as f_score,
        NTILE(5) OVER (ORDER BY monetary) as m_score
    FROM rfm_data
)
SELECT 
    c.customer_name,
    c.customer_segment,
    r.recency,
    r.frequency,
    r.monetary,
    (r.r_score + r.f_score + r.m_score) as rfm_total_score,
    CASE 
        WHEN (r.r_score + r.f_score + r.m_score) >= 13 THEN 'Champions'
        WHEN (r.r_score + r.f_score + r.m_score) >= 10 THEN 'Loyal'
        WHEN (r.r_score + r.f_score + r.m_score) >= 7 THEN 'At Risk'
        ELSE 'Lost'
    END as customer_category
FROM rfm_scores r
JOIN analytics.customers c ON r.customer_id = c.customer_id
ORDER BY rfm_total_score DESC
LIMIT 100;

-- Query 11: Cohort analysis
SELECT 
    DATE_TRUNC('month', first_purchase) as cohort_month,
    DATE_TRUNC('month', transaction_date) as purchase_month,
    COUNT(DISTINCT customer_id) as customers
FROM (
    SELECT 
        customer_id,
        transaction_date,
        MIN(transaction_date) OVER (PARTITION BY customer_id) as first_purchase
    FROM spectrum_schema.historical_sales
) cohorts
GROUP BY 1, 2
ORDER BY 1, 2;

-- Query 12: Product affinity analysis (products bought together)
SELECT 
    s1.product_id as product_a,
    s2.product_id as product_b,
    COUNT(*) as times_bought_together
FROM spectrum_schema.historical_sales s1
JOIN spectrum_schema.historical_sales s2 
    ON s1.customer_id = s2.customer_id 
    AND s1.transaction_date = s2.transaction_date
    AND s1.product_id < s2.product_id
GROUP BY 1, 2
HAVING COUNT(*) > 10
ORDER BY times_bought_together DESC
LIMIT 50;

-- ============================================================================
-- PART 5: Performance Optimization Queries
-- ============================================================================

-- Query 13: Get query execution statistics
SELECT 
    query,
    TRIM(querytxt) as sql_text,
    starttime,
    endtime,
    DATEDIFF(seconds, starttime, endtime) as duration_seconds
FROM stl_query
WHERE userid > 1
    AND starttime >= DATEADD(day, -1, CURRENT_DATE)
ORDER BY duration_seconds DESC
LIMIT 20;

-- Query 14: Check table statistics
SELECT 
    "table",
    size as size_mb,
    tbl_rows as row_count,
    skew_rows as row_skew
FROM svv_table_info
WHERE schema = 'analytics'
ORDER BY size DESC;

-- Query 15: Spectrum scan statistics
SELECT 
    query,
    segment,
    s3_scanned_rows,
    s3_scanned_bytes / 1024 / 1024 / 1024 as s3_scanned_gb,
    s3query_returned_rows
FROM svl_s3query_summary
WHERE query >= (SELECT MAX(query) - 10 FROM svl_s3query_summary)
ORDER BY query DESC;
