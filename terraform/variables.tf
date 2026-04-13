variable "project_id" {
  description = "GCP Project ID"
  type        = string
}

variable "region" {
  description = "GCP region"
}

variable "gcs_bucket_name" {
  description = "GCS bucket name"
  type        = string
}

variable "bq_dataset" {
  description = "BigQuery dataset name"
}