#!/bin/bash
# Setup Script for Hybrid Analytics Solution
# This script sets up the development environment

set -e  # Exit on error

echo "=== Hybrid Analytics Solution - Setup Script ==="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}ℹ $1${NC}"
}

# Check prerequisites
echo ""
echo "Checking prerequisites..."

# Check Python
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
    print_success "Python $PYTHON_VERSION found"
else
    print_error "Python 3 not found. Please install Python 3.9 or higher."
    exit 1
fi

# Check Terraform
if command -v terraform &> /dev/null; then
    TERRAFORM_VERSION=$(terraform --version | head -n1 | cut -d'v' -f2)
    print_success "Terraform $TERRAFORM_VERSION found"
else
    print_error "Terraform not found. Please install Terraform 1.0 or higher."
    exit 1
fi

# Check AWS CLI
if command -v aws &> /dev/null; then
    AWS_VERSION=$(aws --version | cut -d'/' -f2 | cut -d' ' -f1)
    print_success "AWS CLI $AWS_VERSION found"
else
    print_error "AWS CLI not found. Please install AWS CLI v2."
    exit 1
fi

# Set up Python virtual environment
echo ""
echo "Setting up Python virtual environment..."

if [ ! -d "venv" ]; then
    python3 -m venv venv
    print_success "Virtual environment created"
else
    print_info "Virtual environment already exists"
fi

# Activate virtual environment
source venv/bin/activate
print_success "Virtual environment activated"

# Upgrade pip
pip install --upgrade pip > /dev/null 2>&1
print_success "pip upgraded"

# Install Python dependencies
echo ""
echo "Installing Python dependencies..."
pip install -r requirements.txt > /dev/null 2>&1
print_success "Python dependencies installed"

# Create necessary directories
echo ""
echo "Creating project directories..."

mkdir -p data/{raw,partitioned,processed}
mkdir -p logs
mkdir -p tmp

print_success "Project directories created"

# Copy environment template
echo ""
echo "Setting up environment configuration..."

if [ ! -f "config/environments/.env.dev" ]; then
    cp config/environments/.env.example config/environments/.env.dev
    print_success "Environment template copied to .env.dev"
    print_info "Please update config/environments/.env.dev with your AWS configuration"
else
    print_info ".env.dev already exists"
fi

# Initialize Terraform (optional)
read -p "Do you want to initialize Terraform? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Initializing Terraform..."
    cd terraform/environments/dev
    terraform init
    cd ../../..
    print_success "Terraform initialized"
fi

# Verify AWS credentials (optional)
read -p "Do you want to verify AWS credentials? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Verifying AWS credentials..."
    if aws sts get-caller-identity > /dev/null 2>&1; then
        ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
        print_success "AWS credentials verified (Account: $ACCOUNT_ID)"
    else
        print_error "AWS credentials not configured. Run 'aws configure'"
    fi
fi

# Generate sample data (optional)
read -p "Do you want to generate sample data? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Generating sample data..."
    
    python src/data_generators/generate_sales_data.py \
        --records 10000 \
        --format parquet \
        --output data/raw/sales
    print_success "Generated sales data (10,000 records)"
    
    python src/data_generators/generate_customer_data.py \
        --records 5000 \
        --format parquet \
        --output data/raw/customers
    print_success "Generated customer data (5,000 records)"
    
    python src/data_generators/generate_product_data.py \
        --records 1000 \
        --format parquet \
        --output data/raw/products
    print_success "Generated product data (1,000 records)"
fi

# Run tests (optional)
read -p "Do you want to run tests? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Running tests..."
    if pytest tests/ -v; then
        print_success "All tests passed"
    else
        print_error "Some tests failed"
    fi
fi

echo ""
echo "=== Setup Complete ==="
print_success "Environment is ready to use!"
echo ""
echo "Next steps:"
echo "1. Activate virtual environment: source venv/bin/activate"
echo "2. Update config/environments/.env.dev with your AWS configuration"
echo "3. Review the 100-step tutorial: docs/tutorials/100-STEPS-COMPLETE-GUIDE.md"
echo "4. Deploy infrastructure: cd terraform/environments/dev && terraform apply"
echo ""
