# Common Troubleshooting Guide

## Table of Contents
1. [AWS Authentication Issues](#aws-authentication-issues)
2. [Terraform Errors](#terraform-errors)
3. [Python Import Errors](#python-import-errors)
4. [Redshift Connection Issues](#redshift-connection-issues)
5. [Spectrum Query Errors](#spectrum-query-errors)
6. [Data Loading Issues](#data-loading-issues)
7. [Performance Problems](#performance-problems)

## AWS Authentication Issues

### Problem: "Unable to locate credentials"
```
botocore.exceptions.NoCredentialsError: Unable to locate credentials
```

**Solution:**
```bash
# Configure AWS credentials
aws configure --profile hybrid-analytics

# Or set environment variables
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_DEFAULT_REGION=us-east-1
```

### Problem: "Access Denied" errors
**Solution:**
- Verify IAM user has necessary permissions
- Check IAM role trust relationships
- Ensure policies are attached correctly

## Terraform Errors

### Problem: "Error acquiring state lock"
**Solution:**
```bash
# Force unlock (use with caution)
terraform force-unlock LOCK_ID

# Or delete the lock manually in DynamoDB if using remote state
```

### Problem: "Resource already exists"
**Solution:**
```bash
# Import existing resource
terraform import module.s3.aws_s3_bucket.data_lake bucket-name

# Or rename the resource in Terraform
```

### Problem: "Provider version constraint"
**Solution:**
```bash
# Update provider version in terraform block
# Then reinitialize
terraform init -upgrade
```

## Python Import Errors

### Problem: "ModuleNotFoundError"
```
ModuleNotFoundError: No module named 'src'
```

**Solution:**
```bash
# Set PYTHONPATH to project root
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

# Or install package in editable mode
pip install -e .
```

### Problem: "ImportError: cannot import name"
**Solution:**
```bash
# Reinstall dependencies
pip install --force-reinstall -r requirements.txt

# Clear Python cache
find . -type d -name __pycache__ -exec rm -rf {} +
```

## Redshift Connection Issues

### Problem: "Could not connect to server"
**Causes:**
1. Security group not allowing inbound traffic
2. Cluster not in available state
3. Wrong endpoint or credentials

**Solution:**
```bash
# Check cluster status
aws redshift describe-clusters --cluster-identifier your-cluster

# Update security group
aws ec2 authorize-security-group-ingress \
  --group-id sg-xxxxx \
  --protocol tcp \
  --port 5439 \
  --cidr your-ip/32

# Test connection
psql -h cluster-endpoint -U admin -d analytics -p 5439
```

### Problem: "SSL connection required"
**Solution:**
```python
# Add sslmode parameter to connection
conn = psycopg2.connect(
    host=host,
    port=5439,
    database=database,
    user=user,
    password=password,
    sslmode='require'
)
```

## Spectrum Query Errors

### Problem: "External table does not exist"
**Solution:**
```sql
-- Check if Glue database exists
SELECT * FROM svv_external_databases;

-- Check if table exists in Glue
SELECT * FROM svv_external_tables WHERE schemaname = 'spectrum_schema';

-- Recreate external schema if needed
CREATE EXTERNAL SCHEMA spectrum_schema
FROM DATA CATALOG
DATABASE 'analytics_db'
IAM_ROLE 'arn:aws:iam::account:role/RedshiftSpectrumRole';
```

### Problem: "S3ServiceException: Access Denied"
**Solution:**
```bash
# Check IAM role has S3 permissions
aws iam get-role-policy \
  --role-name RedshiftSpectrumRole \
  --policy-name SpectrumS3Access

# Verify IAM role is attached to cluster
aws redshift describe-clusters \
  --cluster-identifier your-cluster \
  --query 'Clusters[0].IamRoles'
```

### Problem: "Spectrum Scan Error: Invalid Parquet file"
**Solution:**
```python
# Verify Parquet file is valid
import pyarrow.parquet as pq
table = pq.read_table('file.parquet')
print(table.schema)

# Re-generate with proper schema
df.to_parquet('file.parquet', engine='pyarrow', compression='snappy')
```

## Data Loading Issues

### Problem: "COPY command fails"
**Common causes:**
1. Incorrect S3 path
2. Missing IAM permissions
3. Data format mismatch

**Solution:**
```sql
-- Check COPY errors
SELECT * FROM stl_load_errors ORDER BY starttime DESC LIMIT 10;

-- Test with smaller dataset
COPY table FROM 's3://bucket/path/' 
IAM_ROLE 'arn:aws:iam::account:role/Role'
FORMAT AS PARQUET
MAXERROR 10;
```

### Problem: "Data type mismatch"
**Solution:**
```sql
-- Create staging table with VARCHAR
CREATE TABLE staging_table (col1 VARCHAR(MAX), col2 VARCHAR(MAX));

-- Load into staging
COPY staging_table FROM 's3://bucket/path/' ...;

-- Transform and insert into final table
INSERT INTO final_table
SELECT col1::INTEGER, col2::DECIMAL(10,2)
FROM staging_table;
```

## Performance Problems

### Problem: "Queries are slow"
**Diagnostic steps:**
```sql
-- Check query execution
EXPLAIN SELECT * FROM table WHERE condition;

-- Review query queue
SELECT * FROM stv_wlm_query_state;

-- Check table statistics
SELECT * FROM svv_table_info WHERE "table" = 'your_table';
```

**Solutions:**
```sql
-- Update statistics
ANALYZE table_name;

-- Vacuum table
VACUUM table_name;

-- Add distribution key
ALTER TABLE table_name ALTER DISTSTYLE KEY DISTKEY (column_name);

-- Add sort key
CREATE TABLE new_table (LIKE old_table) SORTKEY (date_column);
INSERT INTO new_table SELECT * FROM old_table;
```

### Problem: "Spectrum queries scan too much data"
**Solution:**
```sql
-- Use partition pruning
SELECT * FROM spectrum_schema.sales
WHERE year = 2023 AND month = 12;  -- Uses partitions

-- Check what's being scanned
SELECT query, s3_scanned_rows, s3_scanned_bytes
FROM svl_s3query_summary
ORDER BY query DESC LIMIT 10;
```

### Problem: "Out of disk space"
**Solution:**
```sql
-- Check disk usage
SELECT * FROM stv_partitions;

-- Vacuum to reclaim space
VACUUM FULL table_name;

-- Drop unused tables
DROP TABLE IF EXISTS old_table;
```

## Additional Resources

- **AWS Redshift Troubleshooting**: https://docs.aws.amazon.com/redshift/latest/mgmt/troubleshooting.html
- **Spectrum Best Practices**: https://docs.aws.amazon.com/redshift/latest/dg/c-spectrum-best-practices.html
- **Glue Troubleshooting**: https://docs.aws.amazon.com/glue/latest/dg/troubleshooting.html

## Getting Help

If you can't resolve your issue:
1. Check the documentation in `docs/`
2. Search existing GitHub issues
3. Create a new issue with:
   - Error message
   - Steps to reproduce
   - Environment details (Python version, Terraform version, etc.)
   - Relevant logs
