# Hybrid Analytics: Querying S3 Parquet and Redshift using Spectrum

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Terraform](https://img.shields.io/badge/terraform-1.0+-purple.svg)](https://www.terraform.io/)

This repository demonstrates a production-ready hybrid analytics solution that queries historical data stored in Amazon S3 alongside real-time transactional data in Amazon Redshift using Redshift Spectrum. The solution enables unified analytics without loading S3 data into Redshift, leveraging external tables and the AWS Glue Data Catalog.

## 🎯 Overview

The Hybrid Analytics solution provides:
- ✅ **Unified Querying**: Query both S3 data lake and Redshift warehouse with a single SQL query
- ✅ **Cost Optimization**: Store historical data in S3 at lower cost while keeping hot data in Redshift
- ✅ **Scalability**: Spectrum scales independently to query massive datasets in S3
- ✅ **No ETL for Cold Data**: Query S3 data directly without loading into Redshift
- ✅ **Production-Ready**: Modular Python code and Infrastructure as Code with Terraform

## 📚 Complete Documentation

### **[100-Step Tutorial Manual (Novice to Expert)](docs/tutorials/100-STEPS-COMPLETE-GUIDE.md)**
Comprehensive guide covering everything from basics to advanced topics:
- **Steps 1-30**: Beginner Level - Understanding concepts, setup, and data loading
- **Steps 31-60**: Intermediate Level - Redshift tables and Spectrum configuration
- **Steps 61-85**: Advanced Level - ETL patterns, analytics, and optimization
- **Steps 86-100**: Expert Level - Production architecture and best practices

### Quick Links
- **[Getting Started Guide](docs/guides/GETTING-STARTED.md)** - Set up your environment in 10 steps
- **[Architecture Documentation](docs/architecture/ARCHITECTURE.md)** - System design and components
- **[Example Queries](examples/queries/example_queries.sql)** - Ready-to-use SQL queries

## 🏗️ Repository Structure

```
.
├── docs/                           # Documentation
│   ├── tutorials/                  # Step-by-step tutorials
│   │   └── 100-STEPS-COMPLETE-GUIDE.md
│   ├── architecture/               # Architecture diagrams and docs
│   ├── guides/                     # How-to guides
│   ├── api-reference/              # API documentation
│   └── troubleshooting/            # Common issues and solutions
│
├── terraform/                      # Infrastructure as Code
│   ├── modules/                    # Reusable Terraform modules
│   │   ├── vpc/                    # Network infrastructure
│   │   ├── iam/                    # IAM roles and policies
│   │   ├── s3/                     # Data lake buckets
│   │   ├── redshift/               # Redshift cluster
│   │   ├── glue/                   # Glue Data Catalog
│   │   └── spectrum/               # Spectrum configuration
│   └── environments/               # Environment-specific configs
│       ├── dev/                    # Development environment
│       ├── staging/                # Staging environment
│       └── prod/                   # Production environment
│
├── src/                           # Python source code
│   ├── data_generators/           # Generate sample data
│   │   ├── generate_sales_data.py
│   │   ├── generate_customer_data.py
│   │   ├── generate_product_data.py
│   │   └── convert_to_parquet.py
│   ├── etl/                       # ETL pipelines
│   │   ├── s3_uploader.py
│   │   ├── data_partitioner.py
│   │   ├── redshift_loader.py
│   │   └── incremental_loader.py
│   ├── queries/                   # Query execution
│   │   ├── query_executor.py
│   │   └── spectrum_query.py
│   ├── utils/                     # Utilities
│   │   ├── logger.py
│   │   ├── config_loader.py
│   │   └── retry_decorator.py
│   ├── monitoring/                # Monitoring and metrics
│   └── validation/                # Data validation
│
├── tests/                         # Test suites
│   ├── unit/                      # Unit tests
│   ├── integration/               # Integration tests
│   └── e2e/                       # End-to-end tests
│
├── scripts/                       # Automation scripts
│   ├── setup/                     # Setup scripts
│   ├── deployment/                # Deployment automation
│   └── maintenance/               # Maintenance tasks
│
├── config/                        # Configuration files
│   ├── environments/              # Environment configs
│   └── templates/                 # Config templates
│
├── examples/                      # Examples and samples
│   ├── queries/                   # Example SQL queries
│   ├── datasets/                  # Sample datasets
│   └── notebooks/                 # Jupyter notebooks
│
├── requirements.txt               # Python dependencies
├── .gitignore                     # Git ignore rules
└── README.md                      # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Terraform 1.0+
- AWS CLI v2
- AWS Account with appropriate permissions

### 1. Clone Repository
```bash
git clone https://github.com/iotda-ol/hybrid-analytics-querying-s3-parquet-and-redshift-using-spectrum.git
cd hybrid-analytics-querying-s3-parquet-and-redshift-using-spectrum
```

### 2. Run Setup Script
```bash
chmod +x scripts/setup/setup.sh
./scripts/setup/setup.sh
```

### 3. Configure Environment
```bash
# Copy and edit environment file
cp config/environments/.env.example config/environments/.env.dev
# Edit .env.dev with your AWS settings
```

### 4. Generate Sample Data
```bash
source venv/bin/activate
python src/data_generators/generate_sales_data.py --records 10000 --format parquet --output data/sales
```

### 5. Deploy Infrastructure (Optional)
```bash
cd terraform/environments/dev
terraform init
terraform plan
terraform apply
```

For detailed setup instructions, see the **[Getting Started Guide](docs/guides/GETTING-STARTED.md)**.

## 💡 Key Features

### Modular Python Code
- **Reusable components**: Data generators, ETL modules, query executors
- **Clean architecture**: Organized by functionality with clear separation of concerns
- **Type hints**: Full type annotations for better code quality
- **Error handling**: Robust retry logic and error handling
- **Logging**: Structured JSON logging for observability

### Infrastructure as Code
- **Terraform modules**: VPC, IAM, S3, Redshift, Glue, Spectrum
- **Multi-environment**: Dev, Staging, Production configurations
- **Best practices**: Security groups, encryption, least privilege IAM
- **Scalable**: Easy to modify and extend

### Production-Ready
- **Testing**: Unit, integration, and E2E tests
- **CI/CD ready**: GitHub Actions workflows
- **Monitoring**: CloudWatch integration
- **Documentation**: Comprehensive guides and API docs

## 📖 Usage Examples

### Generate and Process Data
```bash
# Generate customer data
python src/data_generators/generate_customer_data.py --records 5000

# Convert CSV to Parquet
python src/data_generators/convert_to_parquet.py \
  --input data/sales.csv \
  --output data/sales.parquet

# Partition data by date
python src/etl/data_partitioner.py \
  --input data/sales.parquet \
  --output data/partitioned/sales \
  --column transaction_date \
  --type date
```

### Upload to S3
```bash
# Upload data to S3
python src/etl/s3_uploader.py \
  --bucket your-data-lake-bucket \
  --local data/sales.parquet \
  --prefix raw/sales/
```

### Execute Queries
```bash
# Run query against Redshift
python src/queries/query_executor.py \
  --host your-cluster.redshift.amazonaws.com \
  --database analytics \
  --user admin \
  --query "SELECT COUNT(*) FROM spectrum_schema.sales"
```

## 🏛️ Architecture

The solution implements a modern data lakehouse architecture:

```
Data Sources → Python ETL → S3 Data Lake (Parquet)
                                    ↓
                            AWS Glue Crawler
                                    ↓
                         AWS Glue Data Catalog
                                    ↓
Amazon Redshift ← Redshift Spectrum ← External Tables
     (Internal Tables)
           ↓
    BI Tools & Analytics
```

See **[Architecture Documentation](docs/architecture/ARCHITECTURE.md)** for details.

## 🧪 Testing

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# Run specific test suite
pytest tests/unit/
pytest tests/integration/
```

## 📊 Example Queries

See **[example_queries.sql](examples/queries/example_queries.sql)** for ready-to-use queries:
- Internal table queries (Redshift)
- External table queries (Spectrum on S3)
- Hybrid queries (joining internal and external)
- Advanced analytics (RFM, cohorts, trends)
- Performance monitoring queries

## 🛠️ Technology Stack

- **Infrastructure**: Terraform, AWS (S3, Redshift, Glue, IAM, VPC)
- **Programming**: Python 3.9+
- **Data Processing**: pandas, pyarrow, boto3
- **Database**: PostgreSQL (Redshift)
- **Data Format**: Parquet, CSV
- **Testing**: pytest, moto
- **Code Quality**: black, flake8, pylint, mypy

## 📝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes with tests
4. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🤝 Support

- **Documentation**: Check the `docs/` folder
- **Issues**: Open an issue on GitHub
- **Discussions**: Use GitHub Discussions for questions

## 🔗 Resources

- [AWS Redshift Documentation](https://docs.aws.amazon.com/redshift/)
- [AWS Glue Documentation](https://docs.aws.amazon.com/glue/)
- [Redshift Spectrum Guide](https://docs.aws.amazon.com/redshift/latest/dg/c-using-spectrum.html)
- [Apache Parquet Format](https://parquet.apache.org/)
- [Terraform AWS Provider](https://registry.terraform.io/providers/hashicorp/aws/latest/docs)

## ⭐ Star History

If you find this project helpful, please consider giving it a star!

---

**Built with ❤️ for the data engineering community**
