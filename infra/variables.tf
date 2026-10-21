variable "project_id" {
  description = "GCP project ID to deploy into."
  type        = string
}

variable "region" {
  description = "GCP region for all resources."
  type        = string
  default     = "us-central1"
}

variable "service_name" {
  description = "Name for the Cloud Run service and related resources."
  type        = string
  default     = "ask-about-rebecca"
}

variable "container_image" {
  description = "Fully qualified image to deploy, e.g. us-central1-docker.pkg.dev/PROJECT/REPO/app:TAG. Set by CI after each build."
  type        = string
  default     = "us-docker.pkg.dev/cloudrun/container/hello" # placeholder so `terraform plan` works before the first image is built
}

variable "db_tier" {
  description = "Cloud SQL machine tier."
  type        = string
  default     = "db-f1-micro" # smallest/cheapest tier; fine for a demo, not for production load
}

variable "anthropic_api_key" {
  description = "Anthropic API key, stored into Secret Manager. Pass via TF_VAR_anthropic_api_key, never commit it."
  type        = string
  sensitive   = true
  default     = ""
}

variable "min_instances" {
  description = "Minimum Cloud Run instances. 0 scales to zero between requests (cheapest, cold starts); 1 keeps it warm."
  type        = number
  default     = 0
}

variable "max_instances" {
  description = "Maximum Cloud Run instances, as a cost ceiling."
  type        = number
  default     = 3
}
