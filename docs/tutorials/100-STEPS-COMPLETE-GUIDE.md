# Complete 100-Step Guide: Hybrid Analytics with S3, Parquet, and Redshift Spectrum

## Table of Contents
- [Beginner Level (Steps 1-30)](#beginner-level)
- [Intermediate Level (Steps 31-60)](#intermediate-level)
- [Advanced Level (Steps 61-85)](#advanced-level)
- [Expert Level (Steps 86-100)](#expert-level)

---

## Beginner Level (Steps 1-30)

### Section 1: Understanding the Basics (Steps 1-10)

#### Step 1: Understanding Data Warehousing Concepts
**Objective**: Learn what a data warehouse is and why it matters.
- A data warehouse is a centralized repository for storing and analyzing large volumes of structured data
- Benefits: Historical analysis, business intelligence, reporting
- Key concepts: OLAP vs OLTP, Star schema, Dimension tables

#### Step 2: Introduction to Amazon S3
**Objective**: Understand S3 as object storage for data lakes.
- S3 is Amazon's scalable object storage service
- Perfect for storing large datasets at low cost
- Supports versioning, lifecycle policies, and encryption
- Learn about buckets, objects, and keys

#### Step 3: Introduction to Amazon Redshift
**Objective**: Understand Redshift as a cloud data warehouse.
- Redshift is a fast, fully managed data warehouse
- Columnar storage for analytical queries
- Massively parallel processing (MPP) architecture
- Best for complex queries on structured data

#### Step 4: What is Redshift Spectrum?
**Objective**: Learn how Spectrum bridges S3 and Redshift.
- Query data directly in S3 without loading it into Redshift
- Extends Redshift queries to your data lake
- Uses external tables and AWS Glue Data Catalog
- Cost-effective for infrequently accessed historical data

#### Step 5: Understanding Parquet Format
**Objective**: Learn why Parquet is ideal for analytics.
- Columnar storage format for Hadoop ecosystem
- Highly compressed and efficient for analytical queries
- Schema evolution support
- Better performance than CSV or JSON for large datasets

#### Step 6: Introduction to AWS Glue Data Catalog
**Objective**: Understand the metadata repository.
- Central metadata repository for data assets
- Stores table definitions, schema, and partitions
- Integrates with Athena, EMR, Redshift Spectrum
- Automatically discovers schema with Glue Crawlers

#### Step 7: Understanding IAM Roles and Permissions
**Objective**: Learn AWS security basics for data access.
- IAM roles grant temporary credentials to AWS services
- Principle of least privilege
- Policy documents define permissions
- Trust relationships for service-to-service access

#### Step 8: Introduction to Terraform
**Objective**: Understand Infrastructure as Code (IaC).
- Terraform manages infrastructure using declarative configuration
- Version control for infrastructure
- Consistent deployments across environments
- State management for tracking resources

#### Step 9: Python for Data Engineering
**Objective**: Learn Python's role in data pipelines.
- Python is the leading language for data engineering
- Libraries: pandas, boto3, pyarrow, sqlalchemy
- ETL workflows and data transformations
- AWS SDK integration

#### Step 10: Setting Up Your Development Environment
**Objective**: Prepare your local machine for development.
```bash
# Install Python 3.9+
python --version

# Install Terraform
terraform --version

# Install AWS CLI
aws --version

# Configure AWS credentials
aws configure
```

### Section 2: Initial Setup (Steps 11-20)

#### Step 11: Clone the Repository
**Objective**: Get the project code on your machine.
```bash
git clone https://github.com/iotda-ol/hybrid-analytics-querying-s3-parquet-and-redshift-using-spectrum.git
cd hybrid-analytics-querying-s3-parquet-and-redshift-using-spectrum
```

#### Step 12: Install Python Dependencies
**Objective**: Set up Python environment.
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

#### Step 13: Configure AWS Profile
**Objective**: Set up AWS credentials for the project.
```bash
aws configure --profile hybrid-analytics
# Enter AWS Access Key ID
# Enter AWS Secret Access Key
# Enter Default region: us-east-1
# Enter Default output format: json
```

#### Step 14: Review Project Structure
**Objective**: Understand the repository organization.
```
├── docs/              # Documentation and tutorials
├── terraform/         # Infrastructure as Code
├── src/              # Python source code
├── tests/            # Test suites
├── scripts/          # Automation scripts
├── config/           # Configuration files
└── examples/         # Sample queries and datasets
```

#### Step 15: Understand the Architecture Diagram
**Objective**: Visualize the complete solution.
- Data sources → S3 (Data Lake)
- AWS Glue Crawler → Glue Data Catalog
- Amazon Redshift + Redshift Spectrum
- BI Tools (QuickSight, Tableau)

#### Step 16: Configure Environment Variables
**Objective**: Set up project-specific configuration.
```bash
cp config/environments/.env.example config/environments/.env.dev
# Edit .env.dev with your AWS account details
```

#### Step 17: Initialize Terraform
**Objective**: Prepare Terraform for infrastructure deployment.
```bash
cd terraform/environments/dev
terraform init
```

#### Step 18: Review Terraform Modules
**Objective**: Understand modular infrastructure components.
- VPC module: Network isolation
- IAM module: Roles and policies
- S3 module: Data lake buckets
- Redshift module: Data warehouse cluster
- Glue module: Data catalog setup

#### Step 19: Validate Terraform Configuration
**Objective**: Check for syntax errors before deployment.
```bash
terraform validate
terraform plan
```

#### Step 20: Create S3 Buckets for Data Lake
**Objective**: Deploy storage infrastructure.
```bash
cd terraform/environments/dev
terraform apply -target=module.s3
```

### Section 3: Data Generation and Loading (Steps 21-30)

#### Step 21: Understanding Sample Data Structure
**Objective**: Learn the schema for demonstration.
- Sales transactions table
- Customer dimension table
- Product dimension table
- Time dimension table

#### Step 22: Generate Sample CSV Data
**Objective**: Create realistic test data.
```bash
python src/data_generators/generate_sales_data.py --records 10000 --format csv
```

#### Step 23: Convert CSV to Parquet
**Objective**: Transform data to columnar format.
```bash
python src/data_generators/convert_to_parquet.py --input data/sales.csv --output data/sales.parquet
```

#### Step 24: Upload Data to S3
**Objective**: Move data to the data lake.
```bash
aws s3 cp data/sales.parquet s3://your-data-lake-bucket/raw/sales/ --recursive
```

#### Step 25: Partition Data by Date
**Objective**: Organize data for efficient querying.
```bash
python src/etl/partition_data.py --source s3://bucket/raw/sales --target s3://bucket/partitioned/sales
```

#### Step 26: Create AWS Glue Crawler
**Objective**: Automatically discover schema.
```bash
cd terraform/environments/dev
terraform apply -target=module.glue
```

#### Step 27: Run Glue Crawler
**Objective**: Populate the Data Catalog.
```bash
aws glue start-crawler --name sales-data-crawler
```

#### Step 28: Verify Glue Catalog Tables
**Objective**: Confirm schema detection.
```bash
aws glue get-table --database-name analytics_db --name sales
```

#### Step 29: Deploy Redshift Cluster
**Objective**: Create the data warehouse.
```bash
cd terraform/environments/dev
terraform apply -target=module.redshift
```

#### Step 30: Connect to Redshift
**Objective**: Verify database connectivity.
```bash
psql -h your-redshift-endpoint.us-east-1.redshift.amazonaws.com -U admin -d analytics -p 5439
```

---

## Intermediate Level (Steps 31-60)

### Section 4: Redshift Internal Tables (Steps 31-40)

#### Step 31: Create Redshift Database Schema
**Objective**: Organize internal tables.
```sql
CREATE SCHEMA IF NOT EXISTS analytics;
CREATE SCHEMA IF NOT EXISTS staging;
```

#### Step 32: Create Customer Dimension Table
**Objective**: Store customer reference data in Redshift.
```sql
CREATE TABLE analytics.customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100),
    email VARCHAR(100),
    country VARCHAR(50),
    registration_date DATE
) DISTSTYLE KEY DISTKEY (customer_id) SORTKEY (customer_id);
```

#### Step 33: Create Product Dimension Table
**Objective**: Store product catalog in Redshift.
```sql
CREATE TABLE analytics.products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(200),
    category VARCHAR(50),
    price DECIMAL(10,2),
    brand VARCHAR(100)
) DISTSTYLE ALL SORTKEY (product_id);
```

#### Step 34: Load Customer Data into Redshift
**Objective**: Populate dimension table.
```sql
COPY analytics.customers
FROM 's3://your-bucket/customers/customers.parquet'
IAM_ROLE 'arn:aws:iam::account-id:role/RedshiftSpectrumRole'
FORMAT AS PARQUET;
```

#### Step 35: Load Product Data into Redshift
**Objective**: Populate product dimension.
```bash
python src/etl/load_to_redshift.py --table products --source s3://bucket/products/
```

#### Step 36: Create Indexes and Statistics
**Objective**: Optimize query performance.
```sql
ANALYZE analytics.customers;
ANALYZE analytics.products;
```

#### Step 37: Implement Slowly Changing Dimension (SCD Type 2)
**Objective**: Track historical changes in dimensions.
```sql
ALTER TABLE analytics.customers ADD COLUMN effective_date DATE;
ALTER TABLE analytics.customers ADD COLUMN expiration_date DATE;
ALTER TABLE analytics.customers ADD COLUMN is_current BOOLEAN;
```

#### Step 38: Create Staging Tables
**Objective**: Prepare for incremental loads.
```sql
CREATE TABLE staging.customers_stage (LIKE analytics.customers);
```

#### Step 39: Implement Upsert Logic
**Objective**: Update existing and insert new records.
```bash
python src/etl/upsert_customers.py
```

#### Step 40: Set Up Vacuum and Analyze Jobs
**Objective**: Maintain table health.
```sql
VACUUM analytics.customers;
ANALYZE analytics.customers;
```

### Section 5: Redshift Spectrum Configuration (Steps 41-50)

#### Step 41: Create IAM Role for Spectrum
**Objective**: Grant Redshift access to S3.
```bash
cd terraform/modules/iam
terraform apply
```

#### Step 42: Attach IAM Role to Redshift Cluster
**Objective**: Enable Spectrum functionality.
```bash
aws redshift modify-cluster-iam-roles \
  --cluster-identifier your-cluster \
  --add-iam-roles arn:aws:iam::account-id:role/RedshiftSpectrumRole
```

#### Step 43: Create External Schema
**Objective**: Link to Glue Data Catalog.
```sql
CREATE EXTERNAL SCHEMA spectrum_schema
FROM DATA CATALOG
DATABASE 'analytics_db'
IAM_ROLE 'arn:aws:iam::account-id:role/RedshiftSpectrumRole'
CREATE EXTERNAL DATABASE IF NOT EXISTS;
```

#### Step 44: Query External Tables
**Objective**: Verify Spectrum access to S3 data.
```sql
SELECT COUNT(*) FROM spectrum_schema.sales;
```

#### Step 45: Create External Table Manually
**Objective**: Define custom external table.
```sql
CREATE EXTERNAL TABLE spectrum_schema.historical_sales (
    transaction_id BIGINT,
    customer_id INT,
    product_id INT,
    quantity INT,
    amount DECIMAL(10,2),
    transaction_date DATE
)
STORED AS PARQUET
LOCATION 's3://your-bucket/historical-sales/';
```

#### Step 46: Partition External Tables
**Objective**: Improve query performance with partitions.
```sql
CREATE EXTERNAL TABLE spectrum_schema.sales_partitioned (
    transaction_id BIGINT,
    customer_id INT,
    product_id INT,
    quantity INT,
    amount DECIMAL(10,2)
)
PARTITIONED BY (year INT, month INT)
STORED AS PARQUET
LOCATION 's3://your-bucket/sales-partitioned/';
```

#### Step 47: Add Partitions to External Table
**Objective**: Register partition metadata.
```sql
ALTER TABLE spectrum_schema.sales_partitioned
ADD PARTITION (year=2023, month=1) LOCATION 's3://your-bucket/sales-partitioned/year=2023/month=01/';
```

#### Step 48: Test Partition Pruning
**Objective**: Verify efficient partition filtering.
```sql
EXPLAIN SELECT * FROM spectrum_schema.sales_partitioned
WHERE year = 2023 AND month = 1;
```

#### Step 49: Create View Combining Internal and External Tables
**Objective**: Unified query interface.
```sql
CREATE VIEW analytics.unified_sales AS
SELECT * FROM analytics.recent_sales
UNION ALL
SELECT * FROM spectrum_schema.historical_sales;
```

#### Step 50: Implement Data Compression
**Objective**: Optimize storage and query performance.
```bash
python src/utils/compress_parquet.py --input s3://bucket/raw/ --output s3://bucket/compressed/
```

### Section 6: Query Optimization (Steps 51-60)

#### Step 51: Analyze Query Execution Plans
**Objective**: Understand query performance.
```sql
EXPLAIN SELECT c.customer_name, SUM(s.amount)
FROM analytics.customers c
JOIN spectrum_schema.sales s ON c.customer_id = s.customer_id
GROUP BY c.customer_name;
```

#### Step 52: Optimize Distribution Keys
**Objective**: Reduce data movement between nodes.
```sql
-- Review current distribution
SELECT * FROM svv_table_info WHERE "table" = 'customers';
```

#### Step 53: Optimize Sort Keys
**Objective**: Improve range query performance.
```sql
-- Analyze zone maps
SELECT * FROM svv_table_info WHERE "table" = 'products';
```

#### Step 54: Implement Result Caching
**Objective**: Reuse query results for identical queries.
```sql
-- Enable result caching (default enabled)
SET enable_result_cache_for_session TO ON;
```

#### Step 55: Use Approximate Aggregations
**Objective**: Trade accuracy for speed when appropriate.
```sql
SELECT APPROXIMATE COUNT(DISTINCT customer_id)
FROM spectrum_schema.sales;
```

#### Step 56: Leverage Late Materialization
**Objective**: Minimize data scanned from S3.
```sql
-- Spectrum automatically uses late materialization
SELECT customer_id, amount
FROM spectrum_schema.sales
WHERE transaction_date BETWEEN '2023-01-01' AND '2023-12-31';
```

#### Step 57: Monitor Query Performance
**Objective**: Identify slow queries.
```sql
SELECT query, TRIM(querytxt) as SQL, starttime, endtime,
       DATEDIFF(seconds, starttime, endtime) as duration
FROM stl_query
WHERE userid > 1
ORDER BY duration DESC
LIMIT 10;
```

#### Step 58: Optimize Spectrum Queries with Pushdown
**Objective**: Filter data at the S3 layer.
```sql
-- Spectrum pushes down filters to S3
SELECT * FROM spectrum_schema.sales
WHERE year = 2023 AND month = 12;
```

#### Step 59: Create Materialized Views
**Objective**: Pre-aggregate data for fast queries.
```sql
CREATE MATERIALIZED VIEW analytics.monthly_sales_summary AS
SELECT DATE_TRUNC('month', transaction_date) as month,
       SUM(amount) as total_sales,
       COUNT(*) as transaction_count
FROM analytics.unified_sales
GROUP BY 1;
```

#### Step 60: Implement Workload Management (WLM)
**Objective**: Allocate resources for different query types.
```sql
-- Configure WLM queues in Redshift parameter group
-- Review queue performance
SELECT * FROM stl_wlm_query ORDER BY start_time DESC LIMIT 10;
```

---

## Advanced Level (Steps 61-85)

### Section 7: Advanced ETL Patterns (Steps 61-70)

#### Step 61: Implement CDC (Change Data Capture)
**Objective**: Track incremental changes efficiently.
```python
# src/etl/cdc_processor.py
from datetime import datetime
import boto3

def process_cdc_changes(source_table, target_s3):
    """Process incremental changes from source to S3"""
    # Implementation in codebase
    pass
```

#### Step 62: Create Incremental Load Pipeline
**Objective**: Load only new/changed data.
```bash
python src/etl/incremental_load.py --table sales --since 2023-12-01
```

#### Step 63: Implement Data Validation Framework
**Objective**: Ensure data quality in pipelines.
```bash
python src/validation/validate_data.py --config config/validation_rules.yaml
```

#### Step 64: Set Up Data Lineage Tracking
**Objective**: Track data flow and transformations.
```python
# src/utils/lineage_tracker.py
def track_lineage(source, target, transformation):
    """Record data lineage metadata"""
    pass
```

#### Step 65: Implement Error Handling and Retry Logic
**Objective**: Build resilient pipelines.
```python
# src/utils/retry_decorator.py
from functools import wraps
import time

def retry_on_failure(max_attempts=3, delay=5):
    """Decorator for retry logic"""
    pass
```

#### Step 66: Create Data Archival Strategy
**Objective**: Move old data to cheaper storage tiers.
```bash
python src/etl/archive_old_data.py --older-than 365 --tier GLACIER
```

#### Step 67: Implement Data Deduplication
**Objective**: Remove duplicate records.
```sql
DELETE FROM analytics.transactions
USING (
    SELECT transaction_id, ROW_NUMBER() OVER (PARTITION BY transaction_id ORDER BY insert_time DESC) as rn
    FROM analytics.transactions
) t
WHERE analytics.transactions.transaction_id = t.transaction_id
AND t.rn > 1;
```

#### Step 68: Create Data Masking for PII
**Objective**: Protect sensitive information.
```python
# src/utils/data_masking.py
def mask_pii(df, columns):
    """Mask personally identifiable information"""
    pass
```

#### Step 69: Implement Schema Evolution
**Objective**: Handle schema changes gracefully.
```python
# src/etl/schema_evolution.py
def evolve_schema(old_schema, new_schema):
    """Manage backward-compatible schema changes"""
    pass
```

#### Step 70: Build Metadata-Driven ETL
**Objective**: Configure pipelines through metadata.
```yaml
# config/etl_metadata.yaml
pipelines:
  - name: sales_pipeline
    source: s3://bucket/raw/sales
    target: analytics.sales
    transformations:
      - type: filter
        column: amount
        operator: ">"
        value: 0
```

### Section 8: Advanced Analytics (Steps 71-80)

#### Step 71: Implement Window Functions
**Objective**: Perform advanced analytical calculations.
```sql
SELECT customer_id, transaction_date, amount,
       SUM(amount) OVER (PARTITION BY customer_id ORDER BY transaction_date) as running_total,
       ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY amount DESC) as rank
FROM analytics.unified_sales;
```

#### Step 72: Create Complex Joins Across Internal and External Tables
**Objective**: Combine hot and cold data seamlessly.
```sql
SELECT c.customer_name, p.product_name,
       SUM(s.amount) as total_spent
FROM analytics.customers c
JOIN spectrum_schema.historical_sales s ON c.customer_id = s.customer_id
JOIN analytics.products p ON s.product_id = p.product_id
GROUP BY c.customer_name, p.product_name
ORDER BY total_spent DESC;
```

#### Step 73: Implement Time-Series Analysis
**Objective**: Analyze trends over time.
```sql
SELECT DATE_TRUNC('day', transaction_date) as day,
       SUM(amount) as daily_sales,
       AVG(SUM(amount)) OVER (ORDER BY DATE_TRUNC('day', transaction_date)
                              ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) as moving_avg_7day
FROM analytics.unified_sales
GROUP BY 1
ORDER BY 1;
```

#### Step 74: Create Customer Segmentation
**Objective**: Group customers by behavior.
```sql
CREATE TABLE analytics.customer_segments AS
SELECT customer_id,
       CASE
           WHEN total_spent > 10000 THEN 'VIP'
           WHEN total_spent > 5000 THEN 'Gold'
           WHEN total_spent > 1000 THEN 'Silver'
           ELSE 'Bronze'
       END as segment
FROM (
    SELECT customer_id, SUM(amount) as total_spent
    FROM analytics.unified_sales
    GROUP BY customer_id
);
```

#### Step 75: Implement Cohort Analysis
**Objective**: Analyze customer retention.
```sql
SELECT DATE_TRUNC('month', first_purchase) as cohort,
       DATE_TRUNC('month', transaction_date) as month,
       COUNT(DISTINCT customer_id) as customers
FROM (
    SELECT customer_id, transaction_date,
           MIN(transaction_date) OVER (PARTITION BY customer_id) as first_purchase
    FROM analytics.unified_sales
) cohorts
GROUP BY 1, 2
ORDER BY 1, 2;
```

#### Step 76: Create Funnel Analysis
**Objective**: Track conversion through stages.
```sql
SELECT
    COUNT(DISTINCT CASE WHEN event = 'view' THEN user_id END) as views,
    COUNT(DISTINCT CASE WHEN event = 'add_to_cart' THEN user_id END) as cart_adds,
    COUNT(DISTINCT CASE WHEN event = 'purchase' THEN user_id END) as purchases
FROM analytics.user_events;
```

#### Step 77: Implement Predictive Analytics Prep
**Objective**: Prepare data for ML models.
```bash
python src/analytics/feature_engineering.py --output s3://bucket/ml-features/
```

#### Step 78: Create Data Aggregation Tables
**Objective**: Pre-calculate common metrics.
```sql
CREATE TABLE analytics.daily_aggregates AS
SELECT DATE_TRUNC('day', transaction_date) as date,
       product_id,
       COUNT(*) as transaction_count,
       SUM(quantity) as total_quantity,
       SUM(amount) as total_revenue
FROM analytics.unified_sales
GROUP BY 1, 2;
```

#### Step 79: Implement Percentile Analysis
**Objective**: Understand distribution of metrics.
```sql
SELECT
    PERCENTILE_CONT(0.25) WITHIN GROUP (ORDER BY amount) as p25,
    PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY amount) as median,
    PERCENTILE_CONT(0.75) WITHIN GROUP (ORDER BY amount) as p75,
    PERCENTILE_CONT(0.95) WITHIN GROUP (ORDER BY amount) as p95
FROM analytics.unified_sales;
```

#### Step 80: Create Multi-Dimensional Analysis
**Objective**: Analyze data across multiple dimensions.
```sql
SELECT region, category, channel,
       SUM(revenue) as total_revenue
FROM analytics.sales_facts
GROUP BY GROUPING SETS (
    (region, category, channel),
    (region, category),
    (region, channel),
    (category, channel),
    (region),
    (category),
    (channel),
    ()
);
```

### Section 9: Performance and Monitoring (Steps 81-85)

#### Step 81: Implement Comprehensive Logging
**Objective**: Track all pipeline activities.
```python
# src/monitoring/logger.py
import logging
from pythonjsonlogger import jsonlogger

def setup_logger(name):
    """Configure structured logging"""
    pass
```

#### Step 82: Set Up CloudWatch Metrics
**Objective**: Monitor infrastructure health.
```bash
python src/monitoring/publish_metrics.py --metric-name ETLDuration --value 300
```

#### Step 83: Create Performance Dashboards
**Objective**: Visualize system metrics.
```bash
# Deploy CloudWatch dashboard
cd terraform/modules/monitoring
terraform apply
```

#### Step 84: Implement Alerting Rules
**Objective**: Get notified of issues.
```yaml
# config/alerts.yaml
alerts:
  - name: HighQueryLatency
    metric: QueryExecutionTime
    threshold: 300
    action: sns:arn:aws:sns:us-east-1:account:alerts
```

#### Step 85: Create Cost Optimization Reports
**Objective**: Track and reduce expenses.
```bash
python src/monitoring/cost_analysis.py --report monthly
```

---

## Expert Level (Steps 86-100)

### Section 10: Advanced Architecture (Steps 86-95)

#### Step 86: Implement Multi-Region Replication
**Objective**: Ensure disaster recovery and low latency.
```bash
cd terraform/modules/replication
terraform apply
```

#### Step 87: Set Up Cross-Account Access
**Objective**: Share data across AWS accounts.
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": {"AWS": "arn:aws:iam::other-account:root"},
    "Action": "s3:GetObject",
    "Resource": "arn:aws:s3:::your-bucket/*"
  }]
}
```

#### Step 88: Implement Data Lake Governance
**Objective**: Control access with Lake Formation.
```bash
cd terraform/modules/lake-formation
terraform apply
```

#### Step 89: Create Advanced Security Controls
**Objective**: Implement defense in depth.
- VPC endpoints for S3 and Redshift
- Encryption at rest and in transit
- KMS key rotation
- Security group hardening

#### Step 90: Implement Automated Scaling
**Objective**: Handle variable workloads.
```python
# src/utils/autoscaler.py
def scale_redshift_cluster(target_utilization=80):
    """Auto-scale Redshift based on metrics"""
    pass
```

#### Step 91: Set Up Blue-Green Deployments
**Objective**: Zero-downtime updates.
```bash
cd scripts/deployment
./blue-green-deploy.sh --environment prod
```

#### Step 92: Implement Data Catalog Search
**Objective**: Make data discoverable.
```bash
python src/utils/catalog_search.py --keyword "customer"
```

#### Step 93: Create Data Quality Framework
**Objective**: Continuous data validation.
```bash
python src/validation/data_quality_checks.py --config config/dq_rules.yaml
```

#### Step 94: Implement Advanced Partitioning Strategies
**Objective**: Optimize for diverse query patterns.
- Time-based partitioning
- Hash partitioning
- Composite partitioning
- Dynamic partition creation

#### Step 95: Set Up Federated Queries
**Objective**: Query across multiple data sources.
```sql
-- Query RDS database from Redshift
SELECT * FROM rds_postgres.public.orders
WHERE order_date > CURRENT_DATE - 7;
```

### Section 11: Production Excellence (Steps 96-100)

#### Step 96: Implement Complete CI/CD Pipeline
**Objective**: Automate testing and deployment.
```yaml
# .github/workflows/cicd.yaml
name: CI/CD Pipeline
on: [push]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run tests
        run: pytest tests/
```

#### Step 97: Create Disaster Recovery Plan
**Objective**: Document recovery procedures.
- RPO (Recovery Point Objective): 1 hour
- RTO (Recovery Time Objective): 4 hours
- Backup verification procedures
- Failover testing schedule

#### Step 98: Implement Advanced Monitoring and Observability
**Objective**: Complete visibility into system behavior.
- Distributed tracing
- Custom metrics
- Log aggregation
- Anomaly detection

#### Step 99: Create Runbooks for Operations
**Objective**: Document operational procedures.
- Incident response procedures
- Escalation paths
- Common troubleshooting steps
- Maintenance windows

#### Step 100: Perform Production Optimization Review
**Objective**: Ensure peak performance and cost-efficiency.
```bash
# Comprehensive system audit
python src/monitoring/system_audit.py --full-report

# Recommendations:
# 1. Review and optimize top 10 slowest queries
# 2. Analyze S3 storage costs and lifecycle policies
# 3. Right-size Redshift cluster
# 4. Review IAM policies for least privilege
# 5. Update documentation and runbooks
```

---

## Appendices

### A. Common Commands Reference
```bash
# Terraform
terraform init
terraform plan
terraform apply
terraform destroy

# AWS CLI
aws s3 cp file.parquet s3://bucket/path/
aws glue start-crawler --name crawler-name
aws redshift describe-clusters

# Python
python -m pytest tests/
python -m pylint src/
python -m black src/
```

### B. Troubleshooting Guide
See `docs/troubleshooting/common-issues.md`

### C. Architecture Diagrams
See `docs/architecture/diagrams/`

### D. API Reference
See `docs/api-reference/`

### E. Performance Tuning Checklist
- [ ] Distribution keys optimized
- [ ] Sort keys aligned with queries
- [ ] Compression encodings applied
- [ ] Statistics up to date
- [ ] Vacuum regularly scheduled
- [ ] WLM queues configured
- [ ] Result caching enabled
- [ ] Spectrum partition pruning verified

---

**Congratulations!** You've completed all 100 steps from novice to expert in Hybrid Analytics with S3, Parquet, and Redshift Spectrum.
