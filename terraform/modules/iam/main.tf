# IAM Module
# Creates IAM roles and policies for Redshift Spectrum and Glue

variable "environment" {
  description = "Environment name"
  type        = string
}

variable "data_lake_bucket" {
  description = "Data lake bucket name"
  type        = string
}

variable "redshift_cluster_id" {
  description = "Redshift cluster identifier"
  type        = string
}

# Redshift Spectrum Role
resource "aws_iam_role" "redshift_spectrum" {
  name = "RedshiftSpectrumRole-${var.environment}"
  
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Principal = {
          Service = "redshift.amazonaws.com"
        }
        Action = "sts:AssumeRole"
      }
    ]
  })
  
  tags = {
    Name = "redshift-spectrum-role-${var.environment}"
  }
}

# Redshift Spectrum Policy
resource "aws_iam_role_policy" "redshift_spectrum" {
  name = "RedshiftSpectrumPolicy"
  role = aws_iam_role.redshift_spectrum.id
  
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "s3:GetObject",
          "s3:ListBucket"
        ]
        Resource = [
          "arn:aws:s3:::${var.data_lake_bucket}",
          "arn:aws:s3:::${var.data_lake_bucket}/*"
        ]
      },
      {
        Effect = "Allow"
        Action = [
          "glue:GetDatabase",
          "glue:GetDatabases",
          "glue:GetTable",
          "glue:GetTables",
          "glue:GetPartition",
          "glue:GetPartitions"
        ]
        Resource = "*"
      }
    ]
  })
}

# Glue Crawler Role
resource "aws_iam_role" "glue_crawler" {
  name = "GlueCrawlerRole-${var.environment}"
  
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Principal = {
          Service = "glue.amazonaws.com"
        }
        Action = "sts:AssumeRole"
      }
    ]
  })
  
  tags = {
    Name = "glue-crawler-role-${var.environment}"
  }
}

# Glue Crawler Policy
resource "aws_iam_role_policy" "glue_crawler" {
  name = "GlueCrawlerPolicy"
  role = aws_iam_role.glue_crawler.id
  
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "s3:GetObject",
          "s3:PutObject",
          "s3:DeleteObject",
          "s3:ListBucket"
        ]
        Resource = [
          "arn:aws:s3:::${var.data_lake_bucket}",
          "arn:aws:s3:::${var.data_lake_bucket}/*"
        ]
      },
      {
        Effect = "Allow"
        Action = [
          "glue:*",
          "logs:CreateLogGroup",
          "logs:CreateLogStream",
          "logs:PutLogEvents"
        ]
        Resource = "*"
      }
    ]
  })
}

# Attach AWS managed policy for Glue
resource "aws_iam_role_policy_attachment" "glue_service" {
  role       = aws_iam_role.glue_crawler.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSGlueServiceRole"
}

# Outputs
output "redshift_spectrum_role_arn" {
  description = "Redshift Spectrum IAM role ARN"
  value       = aws_iam_role.redshift_spectrum.arn
}

output "glue_crawler_role_arn" {
  description = "Glue Crawler IAM role ARN"
  value       = aws_iam_role.glue_crawler.arn
}
