# Main Terraform Configuration
# Hybrid Analytics Solution Infrastructure

terraform {
  required_version = ">= 1.0"
  
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
  
  backend "s3" {
    # Configure backend in backend.tf or via CLI
  }
}

provider "aws" {
  region = var.aws_region
  
  default_tags {
    tags = {
      Project     = "HybridAnalytics"
      Environment = var.environment
      ManagedBy   = "Terraform"
    }
  }
}

# VPC Module
module "vpc" {
  source = "../../modules/vpc"
  
  environment         = var.environment
  vpc_cidr            = var.vpc_cidr
  availability_zones  = var.availability_zones
  private_subnet_cidrs = var.private_subnet_cidrs
  public_subnet_cidrs  = var.public_subnet_cidrs
}

# IAM Module
module "iam" {
  source = "../../modules/iam"
  
  environment        = var.environment
  data_lake_bucket   = var.data_lake_bucket_name
  redshift_cluster_id = var.redshift_cluster_identifier
}

# S3 Module
module "s3" {
  source = "../../modules/s3"
  
  environment          = var.environment
  data_lake_bucket_name = var.data_lake_bucket_name
  logs_bucket_name     = var.logs_bucket_name
  enable_versioning    = var.enable_s3_versioning
  lifecycle_rules      = var.s3_lifecycle_rules
}

# Glue Module
module "glue" {
  source = "../../modules/glue"
  
  environment       = var.environment
  database_name     = var.glue_database_name
  data_lake_bucket  = module.s3.data_lake_bucket_name
  crawler_role_arn  = module.iam.glue_crawler_role_arn
  crawler_schedule  = var.glue_crawler_schedule
}

# Redshift Module
module "redshift" {
  source = "../../modules/redshift"
  
  environment             = var.environment
  cluster_identifier      = var.redshift_cluster_identifier
  database_name           = var.redshift_database_name
  master_username         = var.redshift_master_username
  master_password         = var.redshift_master_password
  node_type               = var.redshift_node_type
  number_of_nodes         = var.redshift_number_of_nodes
  vpc_id                  = module.vpc.vpc_id
  subnet_ids              = module.vpc.private_subnet_ids
  spectrum_role_arn       = module.iam.redshift_spectrum_role_arn
  allowed_cidr_blocks     = var.redshift_allowed_cidr_blocks
}

# Spectrum Configuration Module
module "spectrum" {
  source = "../../modules/spectrum"
  
  environment          = var.environment
  redshift_cluster_id  = module.redshift.cluster_id
  glue_database_name   = module.glue.database_name
  spectrum_role_arn    = module.iam.redshift_spectrum_role_arn
  
  depends_on = [module.redshift, module.glue]
}
