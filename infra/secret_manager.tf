resource "google_secret_manager_secret" "anthropic_api_key" {
  secret_id = "${var.service_name}-anthropic-api-key"

  replication {
    auto {}
  }
}

resource "google_secret_manager_secret_version" "anthropic_api_key" {
  secret      = google_secret_manager_secret.anthropic_api_key.id
  secret_data = var.anthropic_api_key
}

resource "google_secret_manager_secret" "database_url" {
  secret_id = "${var.service_name}-database-url"

  replication {
    auto {}
  }
}

resource "google_secret_manager_secret_version" "database_url" {
  secret = google_secret_manager_secret.database_url.id
  secret_data = join("", [
    "postgresql://", google_sql_user.app.name, ":", random_password.db.result,
    "@localhost/", google_sql_database.app.name,
    "?host=/cloudsql/", google_sql_database_instance.postgres.connection_name,
  ])
}
