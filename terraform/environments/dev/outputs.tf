# Outputs for Development Environment

output "vpc_id" {
  description = "VPC ID"
  value       = module.vpc.vpc_id
}

output "data_lake_bucket" {
  description = "Data lake S3 bucket name"
  value       = module.s3.data_lake_bucket_name
}

output "glue_database_name" {
  description = "Glue database name"
  value       = module.glue.database_name
}

output "redshift_cluster_endpoint" {
  description = "Redshift cluster endpoint"
  value       = module.redshift.cluster_endpoint
  sensitive   = true
}

output "redshift_cluster_id" {
  description = "Redshift cluster identifier"
  value       = module.redshift.cluster_id
}

output "spectrum_role_arn" {
  description = "Redshift Spectrum IAM role ARN"
  value       = module.iam.redshift_spectrum_role_arn
}

output "glue_crawler_name" {
  description = "Glue crawler name"
  value       = module.glue.crawler_name
}
