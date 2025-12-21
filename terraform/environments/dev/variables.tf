# Variables for Development Environment

variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "environment" {
  description = "Environment name"
  type        = string
  default     = "dev"
}

# VPC Variables
variable "vpc_cidr" {
  description = "CIDR block for VPC"
  type        = string
  default     = "10.0.0.0/16"
}

variable "availability_zones" {
  description = "Availability zones"
  type        = list(string)
  default     = ["us-east-1a", "us-east-1b"]
}

variable "private_subnet_cidrs" {
  description = "CIDR blocks for private subnets"
  type        = list(string)
  default     = ["10.0.1.0/24", "10.0.2.0/24"]
}

variable "public_subnet_cidrs" {
  description = "CIDR blocks for public subnets"
  type        = list(string)
  default     = ["10.0.101.0/24", "10.0.102.0/24"]
}

# S3 Variables
variable "data_lake_bucket_name" {
  description = "S3 bucket name for data lake"
  type        = string
  default     = "hybrid-analytics-data-lake-dev"
}

variable "logs_bucket_name" {
  description = "S3 bucket name for logs"
  type        = string
  default     = "hybrid-analytics-logs-dev"
}

variable "enable_s3_versioning" {
  description = "Enable S3 bucket versioning"
  type        = bool
  default     = true
}

variable "s3_lifecycle_rules" {
  description = "S3 lifecycle rules"
  type        = list(object({
    id          = string
    prefix      = string
    enabled     = bool
    transition_days = number
    storage_class   = string
  }))
  default = [
    {
      id              = "archive-old-data"
      prefix          = "historical/"
      enabled         = true
      transition_days = 90
      storage_class   = "GLACIER"
    }
  ]
}

# Glue Variables
variable "glue_database_name" {
  description = "AWS Glue database name"
  type        = string
  default     = "analytics_db"
}

variable "glue_crawler_schedule" {
  description = "Glue crawler schedule (cron expression)"
  type        = string
  default     = "cron(0 2 * * ? *)"  # Daily at 2 AM UTC
}

# Redshift Variables
variable "redshift_cluster_identifier" {
  description = "Redshift cluster identifier"
  type        = string
  default     = "hybrid-analytics-dev"
}

variable "redshift_database_name" {
  description = "Redshift database name"
  type        = string
  default     = "analytics"
}

variable "redshift_master_username" {
  description = "Redshift master username"
  type        = string
  default     = "admin"
  sensitive   = true
}

variable "redshift_master_password" {
  description = "Redshift master password"
  type        = string
  sensitive   = true
}

variable "redshift_node_type" {
  description = "Redshift node type"
  type        = string
  default     = "dc2.large"
}

variable "redshift_number_of_nodes" {
  description = "Number of Redshift nodes"
  type        = number
  default     = 2
}

variable "redshift_allowed_cidr_blocks" {
  description = "CIDR blocks allowed to access Redshift"
  type        = list(string)
  default     = []
}
