output "bucket_name" {
  value = aws_s3_bucket.datalake.bucket
}

output "glue_database" {
  value = var.database_name
}

output "product_glue_jobs" {
  value = { for key, job in aws_glue_job.product_jobs : key => job.name }
}

output "product_glue_scripts" {
  value = { for key, obj in aws_s3_object.glue_scripts : key => "s3://${obj.bucket}/${obj.key}" }
}

