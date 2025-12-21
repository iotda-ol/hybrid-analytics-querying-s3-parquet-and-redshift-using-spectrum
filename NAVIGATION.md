# Repository Navigation Guide

Welcome to the Hybrid Analytics Solution! This guide helps you navigate the repository and find what you need.

## 🎯 Where to Start

### For Beginners
1. **[100-Step Tutorial](docs/tutorials/100-STEPS-COMPLETE-GUIDE.md)** - Start here! Complete guide from novice to expert
2. **[Getting Started Guide](docs/guides/GETTING-STARTED.md)** - Quick setup in 10 steps
3. **[README.md](README.md)** - Overview and quick start

### For Developers
1. **[Architecture Documentation](docs/architecture/ARCHITECTURE.md)** - System design and components
2. **[Python Source Code](src/)** - All application code
3. **[Example Queries](examples/queries/example_queries.sql)** - Ready-to-use SQL queries

### For DevOps/SRE
1. **[Terraform Modules](terraform/modules/)** - Infrastructure as Code
2. **[Setup Scripts](scripts/setup/)** - Automation scripts
3. **[Troubleshooting Guide](docs/troubleshooting/COMMON-ISSUES.md)** - Common issues and solutions

## 📂 Directory Structure Guide

### `/docs` - Documentation
- `tutorials/` - Step-by-step tutorials
  - `100-STEPS-COMPLETE-GUIDE.md` - **The main tutorial** ⭐
- `architecture/` - System architecture and design
- `guides/` - How-to guides
- `troubleshooting/` - Problem-solving guides
- `api-reference/` - API documentation (future)

### `/src` - Python Source Code
- `data_generators/` - Generate sample data
  - Use these to create test datasets
- `etl/` - ETL pipelines
  - Upload to S3, partition data, load to Redshift
- `queries/` - Query execution
  - Run queries against Redshift and Spectrum
- `utils/` - Common utilities
  - Logging, configuration, retry logic
- `monitoring/` - Monitoring tools (future)
- `validation/` - Data validation (future)

### `/terraform` - Infrastructure as Code
- `modules/` - Reusable Terraform modules
  - `vpc/` - Network infrastructure
  - `iam/` - IAM roles and policies
  - `s3/` - Data lake buckets
  - `redshift/` - Redshift cluster
  - `glue/` - Glue Data Catalog
  - `spectrum/` - Spectrum configuration
- `environments/` - Environment-specific configs
  - `dev/` - Development environment
  - `staging/` - Staging environment
  - `prod/` - Production environment

### `/tests` - Test Suites
- `unit/` - Unit tests
- `integration/` - Integration tests (future)
- `e2e/` - End-to-end tests (future)

### `/scripts` - Automation Scripts
- `setup/` - Environment setup
  - `setup.sh` - **Run this first** ⭐
- `deployment/` - Deployment automation (future)
- `maintenance/` - Maintenance tasks (future)

### `/config` - Configuration Files
- `environments/` - Environment variables
  - `.env.example` - Template for environment config
- `templates/` - Configuration templates (future)

### `/examples` - Examples and Samples
- `queries/` - Example SQL queries
  - `example_queries.sql` - **15 ready-to-use queries** ⭐
- `datasets/` - Sample datasets (future)
- `notebooks/` - Jupyter notebooks (future)

## 🔍 Finding What You Need

### "I want to learn about hybrid analytics"
→ Start with [100-Step Tutorial](docs/tutorials/100-STEPS-COMPLETE-GUIDE.md)

### "I want to set up the environment"
→ Run [setup script](scripts/setup/setup.sh) or follow [Getting Started](docs/guides/GETTING-STARTED.md)

### "I want to generate sample data"
→ Use scripts in [src/data_generators/](src/data_generators/)
```bash
python src/data_generators/generate_sales_data.py --records 10000
```

### "I want to deploy infrastructure"
→ Use [Terraform modules](terraform/environments/dev/)
```bash
cd terraform/environments/dev
terraform init
terraform apply
```

### "I want to query data"
→ See [example queries](examples/queries/example_queries.sql) or use [query executor](src/queries/query_executor.py)

### "I have a problem"
→ Check [Troubleshooting Guide](docs/troubleshooting/COMMON-ISSUES.md)

### "I want to understand the architecture"
→ Read [Architecture Documentation](docs/architecture/ARCHITECTURE.md)

### "I want to run tests"
→ Use pytest with tests in [tests/](tests/)
```bash
pytest tests/
```

## 📚 Documentation Index

| Document | Purpose | Audience |
|----------|---------|----------|
| [README.md](README.md) | Project overview | Everyone |
| [100-Step Tutorial](docs/tutorials/100-STEPS-COMPLETE-GUIDE.md) | Complete learning path | Beginners to Experts |
| [Getting Started](docs/guides/GETTING-STARTED.md) | Quick setup guide | New users |
| [Architecture](docs/architecture/ARCHITECTURE.md) | System design | Developers, Architects |
| [Troubleshooting](docs/troubleshooting/COMMON-ISSUES.md) | Problem solving | All users |
| [PROJECT-SUMMARY.md](PROJECT-SUMMARY.md) | Project statistics | Contributors |

## 🔧 Common Tasks Quick Reference

### Generate Data
```bash
# Sales data
python src/data_generators/generate_sales_data.py --records 10000 --format parquet

# Customer data
python src/data_generators/generate_customer_data.py --records 5000

# Product data
python src/data_generators/generate_product_data.py --records 1000
```

### Upload to S3
```bash
python src/etl/s3_uploader.py \
  --bucket your-bucket \
  --local data/file.parquet \
  --prefix raw/sales/
```

### Partition Data
```bash
python src/etl/data_partitioner.py \
  --input data/sales.parquet \
  --output data/partitioned/sales \
  --column transaction_date \
  --type date
```

### Deploy Infrastructure
```bash
cd terraform/environments/dev
terraform init
terraform plan
terraform apply
```

### Run Tests
```bash
# All tests
pytest tests/

# Unit tests only
pytest tests/unit/

# With coverage
pytest tests/ --cov=src
```

## 🎓 Learning Path

### Level 1: Beginner
1. Read README.md
2. Follow Getting Started Guide
3. Complete Steps 1-30 of 100-Step Tutorial
4. Generate sample data
5. Explore example queries

### Level 2: Intermediate
1. Complete Steps 31-60 of tutorial
2. Deploy dev infrastructure with Terraform
3. Load data to S3 and Redshift
4. Run example queries
5. Understand architecture

### Level 3: Advanced
1. Complete Steps 61-85 of tutorial
2. Implement ETL pipelines
3. Optimize queries
4. Set up monitoring
5. Review test suite

### Level 4: Expert
1. Complete Steps 86-100 of tutorial
2. Deploy production infrastructure
3. Implement CI/CD
4. Set up disaster recovery
5. Contribute improvements

## 🤝 Contributing

See individual module README files for specific contribution guidelines.

## 📞 Getting Help

1. Check this navigation guide
2. Read relevant documentation
3. Review troubleshooting guide
4. Search GitHub issues
5. Create new issue with details

---

**Happy Learning!** 🚀

Start with the [100-Step Tutorial](docs/tutorials/100-STEPS-COMPLETE-GUIDE.md) for the best learning experience.
