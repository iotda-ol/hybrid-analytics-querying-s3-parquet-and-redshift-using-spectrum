# Getting Started Guide

## Quick Start

Follow these steps to get the Hybrid Analytics solution up and running.

## Prerequisites

### Required Software
- Python 3.9 or higher
- Terraform 1.0 or higher
- AWS CLI v2
- Git
- PostgreSQL client (psql)

### AWS Account Requirements
- Active AWS account
- IAM user with administrator access
- AWS CLI configured with credentials

## Step 1: Clone the Repository

```bash
git clone https://github.com/iotda-ol/hybrid-analytics-querying-s3-parquet-and-redshift-using-spectrum.git
cd hybrid-analytics-querying-s3-parquet-and-redshift-using-spectrum
```

## Step 2: Set Up Python Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Step 3: Configure AWS Credentials

```bash
# Configure AWS CLI
aws configure --profile hybrid-analytics

# Verify configuration
aws sts get-caller-identity --profile hybrid-analytics
```

## Step 4: Set Up Environment Variables

```bash
# Copy example environment file
cp config/environments/.env.example config/environments/.env.dev

# Edit with your values
nano config/environments/.env.dev
```

Update the following values:
- `AWS_ACCOUNT_ID`: Your AWS account ID
- `AWS_REGION`: Your preferred AWS region
- `DATA_LAKE_BUCKET`: Unique S3 bucket name for data lake
- `REDSHIFT_PASSWORD`: Strong password for Redshift

## Step 5: Initialize Terraform

```bash
cd terraform/environments/dev

# Initialize Terraform
terraform init

# Review the plan
terraform plan
```

## Step 6: Deploy Infrastructure (Optional)

**Note**: This will create AWS resources and incur costs.

```bash
# Deploy all infrastructure
terraform apply

# Or deploy specific modules
terraform apply -target=module.s3
terraform apply -target=module.iam
terraform apply -target=module.glue
```

## Step 7: Generate Sample Data

```bash
# Return to project root
cd ../../..

# Create data directory
mkdir -p data

# Generate sample sales data
python src/data_generators/generate_sales_data.py \
  --records 10000 \
  --format parquet \
  --output data/sales

# Generate customer data
python src/data_generators/generate_customer_data.py \
  --records 5000 \
  --format parquet \
  --output data/customers

# Generate product data
python src/data_generators/generate_product_data.py \
  --records 1000 \
  --format parquet \
  --output data/products
```

## Step 8: Upload Data to S3 (Optional)

```bash
# Set environment variables
export AWS_PROFILE=hybrid-analytics
export DATA_LAKE_BUCKET=$(terraform -chdir=terraform/environments/dev output -raw data_lake_bucket 2>/dev/null || echo "your-bucket-name")

# Upload sales data
python src/etl/s3_uploader.py \
  --bucket $DATA_LAKE_BUCKET \
  --local data/sales.parquet \
  --prefix raw/sales/

# Upload customer data
python src/etl/s3_uploader.py \
  --bucket $DATA_LAKE_BUCKET \
  --local data/customers.parquet \
  --prefix raw/customers/

# Upload product data
python src/etl/s3_uploader.py \
  --bucket $DATA_LAKE_BUCKET \
  --local data/products.parquet \
  --prefix raw/products/
```

## Step 9: Run Glue Crawlers (Optional)

```bash
# Start sales crawler
aws glue start-crawler --name sales-data-crawler-dev

# Check crawler status
aws glue get-crawler --name sales-data-crawler-dev

# View discovered tables
aws glue get-tables --database-name analytics_db
```

## Step 10: Verify Setup

```bash
# Run tests
pytest tests/

# Check Python code
python -m pytest tests/unit/

# Validate Terraform
cd terraform/environments/dev
terraform validate
```

## Next Steps

### Learning Path
1. **Beginners**: Start with the [100-Step Tutorial](../tutorials/100-STEPS-COMPLETE-GUIDE.md)
2. **Intermediate**: Review [Architecture Documentation](../architecture/ARCHITECTURE.md)
3. **Advanced**: Explore [API Reference](../api-reference/)

### Common Tasks
- **Generate more data**: See `src/data_generators/`
- **Run ETL pipelines**: See `src/etl/`
- **Execute queries**: See `src/queries/`
- **Monitor system**: See `src/monitoring/`

### Useful Commands

```bash
# Activate Python environment
source venv/bin/activate

# Run data generator
python src/data_generators/generate_sales_data.py --records 50000

# Partition data
python src/etl/data_partitioner.py \
  --input data/sales.parquet \
  --output data/partitioned/sales \
  --column transaction_date \
  --type date

# Execute query
python src/queries/query_executor.py \
  --host your-cluster.redshift.amazonaws.com \
  --database analytics \
  --user admin \
  --query "SELECT COUNT(*) FROM sales"

# Apply Terraform changes
cd terraform/environments/dev
terraform apply
```

## Troubleshooting

### Python Import Errors
```bash
# Ensure you're in the project root and virtual environment is activated
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

### AWS Authentication Issues
```bash
# Verify AWS credentials
aws sts get-caller-identity --profile hybrid-analytics

# Re-configure if needed
aws configure --profile hybrid-analytics
```

### Terraform State Issues
```bash
# Refresh state
terraform refresh

# Re-initialize if needed
terraform init -reconfigure
```

## Clean Up

To avoid ongoing charges, destroy resources when done:

```bash
cd terraform/environments/dev

# Destroy all resources
terraform destroy

# Or destroy specific modules
terraform destroy -target=module.redshift
```

## Support

- **Documentation**: Check `docs/` folder
- **Issues**: Open an issue on GitHub
- **Examples**: See `examples/` folder

## Additional Resources

- [AWS Redshift Documentation](https://docs.aws.amazon.com/redshift/)
- [AWS Glue Documentation](https://docs.aws.amazon.com/glue/)
- [Redshift Spectrum Guide](https://docs.aws.amazon.com/redshift/latest/dg/c-using-spectrum.html)
- [Apache Parquet Format](https://parquet.apache.org/)
