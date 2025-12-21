# Glue Module
# Creates AWS Glue Data Catalog database and crawlers

variable "environment" {
  description = "Environment name"
  type        = string
}

variable "database_name" {
  description = "Glue database name"
  type        = string
}

variable "data_lake_bucket" {
  description = "Data lake bucket name"
  type        = string
}

variable "crawler_role_arn" {
  description = "IAM role ARN for Glue crawler"
  type        = string
}

variable "crawler_schedule" {
  description = "Crawler schedule (cron expression)"
  type        = string
  default     = "cron(0 2 * * ? *)"
}

# Glue Database
resource "aws_glue_catalog_database" "main" {
  name        = var.database_name
  description = "Analytics database for hybrid analytics solution"
  
  catalog_id = data.aws_caller_identity.current.account_id
}

# Glue Crawler for Sales Data
resource "aws_glue_crawler" "sales" {
  name          = "sales-data-crawler-${var.environment}"
  role          = var.crawler_role_arn
  database_name = aws_glue_catalog_database.main.name
  
  schedule = var.crawler_schedule
  
  s3_target {
    path = "s3://${var.data_lake_bucket}/sales/"
  }
  
  schema_change_policy {
    delete_behavior = "LOG"
    update_behavior = "UPDATE_IN_DATABASE"
  }
  
  tags = {
    Name = "sales-crawler-${var.environment}"
  }
}

# Glue Crawler for Customer Data
resource "aws_glue_crawler" "customers" {
  name          = "customers-data-crawler-${var.environment}"
  role          = var.crawler_role_arn
  database_name = aws_glue_catalog_database.main.name
  
  schedule = var.crawler_schedule
  
  s3_target {
    path = "s3://${var.data_lake_bucket}/customers/"
  }
  
  schema_change_policy {
    delete_behavior = "LOG"
    update_behavior = "UPDATE_IN_DATABASE"
  }
  
  tags = {
    Name = "customers-crawler-${var.environment}"
  }
}

# Glue Crawler for Product Data
resource "aws_glue_crawler" "products" {
  name          = "products-data-crawler-${var.environment}"
  role          = var.crawler_role_arn
  database_name = aws_glue_catalog_database.main.name
  
  schedule = var.crawler_schedule
  
  s3_target {
    path = "s3://${var.data_lake_bucket}/products/"
  }
  
  schema_change_policy {
    delete_behavior = "LOG"
    update_behavior = "UPDATE_IN_DATABASE"
  }
  
  tags = {
    Name = "products-crawler-${var.environment}"
  }
}

data "aws_caller_identity" "current" {}

# Outputs
output "database_name" {
  description = "Glue database name"
  value       = aws_glue_catalog_database.main.name
}

output "database_arn" {
  description = "Glue database ARN"
  value       = aws_glue_catalog_database.main.arn
}

output "crawler_name" {
  description = "Primary crawler name"
  value       = aws_glue_crawler.sales.name
}

output "sales_crawler_arn" {
  description = "Sales crawler ARN"
  value       = aws_glue_crawler.sales.arn
}

output "customers_crawler_arn" {
  description = "Customers crawler ARN"
  value       = aws_glue_crawler.customers.arn
}

output "products_crawler_arn" {
  description = "Products crawler ARN"
  value       = aws_glue_crawler.products.arn
}
