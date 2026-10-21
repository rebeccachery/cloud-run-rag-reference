output "service_url" {
  description = "Public URL of the deployed Cloud Run service."
  value       = google_cloud_run_v2_service.app.uri
}

output "artifact_registry_repo" {
  description = "Artifact Registry path CI should push images to."
  value       = "${var.region}-docker.pkg.dev/${var.project_id}/${google_artifact_registry_repository.app.repository_id}"
}

output "runtime_service_account" {
  description = "Service account email the Cloud Run revision runs as."
  value       = google_service_account.runtime.email
}

output "cloud_sql_connection_name" {
  description = "Cloud SQL instance connection name, for the Cloud SQL Auth Proxy."
  value       = google_sql_database_instance.postgres.connection_name
}
