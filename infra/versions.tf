terraform {
  required_version = ">= 1.7"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 6.0"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.6"
    }
  }

  # Recommended for anything beyond a solo portfolio demo: a GCS backend keeps
  # state off a laptop and makes `terraform apply` safe to run from CI.
  #
  # backend "gcs" {
  #   bucket = "REPLACE_WITH_YOUR_TF_STATE_BUCKET"
  #   prefix = "generative-ai-web-app-cloud-run"
  # }
}

provider "google" {
  project = var.project_id
  region  = var.region
}
