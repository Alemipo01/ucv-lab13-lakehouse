variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "bucket_name" {
  type    = string
  default = "ucv-bigdata-products"
}

variable "database_name" {
  type    = string
  default = "products_db"
}

variable "glue_role_arn" {
  type    = string
  default = "arn:aws:iam::000000000000:role/ucv-glue-role"
}

variable "glue_job_run_timeout" {
  type    = number
  default = 30
}

