# Redshift Module
# Creates Amazon Redshift cluster for data warehousing

variable "environment" {
  description = "Environment name"
  type        = string
}

variable "cluster_identifier" {
  description = "Redshift cluster identifier"
  type        = string
}

variable "database_name" {
  description = "Database name"
  type        = string
}

variable "master_username" {
  description = "Master username"
  type        = string
  sensitive   = true
}

variable "master_password" {
  description = "Master password"
  type        = string
  sensitive   = true
}

variable "node_type" {
  description = "Node type"
  type        = string
  default     = "dc2.large"
}

variable "number_of_nodes" {
  description = "Number of nodes"
  type        = number
  default     = 2
}

variable "vpc_id" {
  description = "VPC ID"
  type        = string
}

variable "subnet_ids" {
  description = "Subnet IDs for cluster subnet group"
  type        = list(string)
}

variable "spectrum_role_arn" {
  description = "IAM role ARN for Redshift Spectrum"
  type        = string
}

variable "allowed_cidr_blocks" {
  description = "CIDR blocks allowed to access Redshift"
  type        = list(string)
  default     = []
}

# Subnet Group
resource "aws_redshift_subnet_group" "main" {
  name       = "${var.cluster_identifier}-subnet-group"
  subnet_ids = var.subnet_ids
  
  tags = {
    Name = "${var.cluster_identifier}-subnet-group"
  }
}

# Security Group
resource "aws_security_group" "redshift" {
  name        = "${var.cluster_identifier}-sg"
  description = "Security group for Redshift cluster"
  vpc_id      = var.vpc_id
  
  ingress {
    from_port   = 5439
    to_port     = 5439
    protocol    = "tcp"
    cidr_blocks = var.allowed_cidr_blocks
    description = "Redshift access"
  }
  
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
    description = "Allow all outbound"
  }
  
  tags = {
    Name = "${var.cluster_identifier}-sg"
  }
}

# Parameter Group
resource "aws_redshift_parameter_group" "main" {
  name   = "${var.cluster_identifier}-params"
  family = "redshift-1.0"
  
  parameter {
    name  = "enable_user_activity_logging"
    value = "true"
  }
  
  parameter {
    name  = "require_ssl"
    value = "true"
  }
  
  tags = {
    Name = "${var.cluster_identifier}-params"
  }
}

# Redshift Cluster
resource "aws_redshift_cluster" "main" {
  cluster_identifier = var.cluster_identifier
  database_name      = var.database_name
  master_username    = var.master_username
  master_password    = var.master_password
  node_type          = var.node_type
  number_of_nodes    = var.number_of_nodes
  
  cluster_subnet_group_name    = aws_redshift_subnet_group.main.name
  vpc_security_group_ids       = [aws_security_group.redshift.id]
  cluster_parameter_group_name = aws_redshift_parameter_group.main.name
  
  iam_roles = [var.spectrum_role_arn]
  
  encrypted                 = true
  enhanced_vpc_routing      = true
  publicly_accessible       = false
  automated_snapshot_retention_period = 7
  
  skip_final_snapshot       = var.environment != "prod"
  final_snapshot_identifier = var.environment == "prod" ? "${var.cluster_identifier}-final-snapshot" : null
  
  tags = {
    Name = var.cluster_identifier
  }
}

# Outputs
output "cluster_id" {
  description = "Redshift cluster ID"
  value       = aws_redshift_cluster.main.id
}

output "cluster_endpoint" {
  description = "Redshift cluster endpoint"
  value       = aws_redshift_cluster.main.endpoint
  sensitive   = true
}

output "cluster_arn" {
  description = "Redshift cluster ARN"
  value       = aws_redshift_cluster.main.arn
}

output "cluster_security_group_id" {
  description = "Security group ID for Redshift cluster"
  value       = aws_security_group.redshift.id
}
