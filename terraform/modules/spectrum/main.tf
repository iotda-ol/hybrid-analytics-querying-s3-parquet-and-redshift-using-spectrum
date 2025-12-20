# Spectrum Module
# Configures Redshift Spectrum for querying S3 data

variable "environment" {
  description = "Environment name"
  type        = string
}

variable "redshift_cluster_id" {
  description = "Redshift cluster identifier"
  type        = string
}

variable "glue_database_name" {
  description = "Glue database name"
  type        = string
}

variable "spectrum_role_arn" {
  description = "IAM role ARN for Spectrum"
  type        = string
}

# Note: Spectrum configuration is primarily done via SQL
# This module documents the configuration approach

# Output SQL commands for Spectrum setup
output "spectrum_setup_sql" {
  description = "SQL commands to set up Spectrum"
  value = <<-EOT
    -- Create external schema linking to Glue Data Catalog
    CREATE EXTERNAL SCHEMA spectrum_schema
    FROM DATA CATALOG
    DATABASE '${var.glue_database_name}'
    IAM_ROLE '${var.spectrum_role_arn}'
    CREATE EXTERNAL DATABASE IF NOT EXISTS;
    
    -- Grant usage on external schema
    GRANT USAGE ON SCHEMA spectrum_schema TO PUBLIC;
    
    -- Grant select on all tables in external schema
    GRANT SELECT ON ALL TABLES IN SCHEMA spectrum_schema TO PUBLIC;
  EOT
}

output "spectrum_query_example" {
  description = "Example Spectrum query"
  value = <<-EOT
    -- Query external table in S3 via Spectrum
    SELECT COUNT(*) FROM spectrum_schema.sales;
    
    -- Join internal and external tables
    SELECT 
      c.customer_name,
      SUM(s.amount) as total_sales
    FROM analytics.customers c
    JOIN spectrum_schema.sales s ON c.customer_id = s.customer_id
    GROUP BY c.customer_name
    ORDER BY total_sales DESC
    LIMIT 10;
  EOT
}

output "database_name" {
  description = "Glue database name for Spectrum"
  value       = var.glue_database_name
}

output "role_arn" {
  description = "IAM role ARN for Spectrum"
  value       = var.spectrum_role_arn
}
