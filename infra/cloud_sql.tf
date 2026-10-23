resource "random_password" "db" {
  length  = 24
  special = false
}

resource "google_sql_database_instance" "postgres" {
  name             = "${var.service_name}-db"
  database_version = "POSTGRES_16"
  region           = var.region

  settings {
    tier = var.db_tier

    # pgvector ships as a built-in extension on Cloud SQL for Postgres 16; no
    # custom flag is required, but CREATE EXTENSION vector must still be run
    # once against the database (handled by app/db.py::init_schema on boot).
    #
    # Public IP stays enabled, but nothing is reachable through it directly:
    # Cloud Run connects via the Cloud SQL Auth Proxy's encrypted Unix-socket
    # tunnel (see the `volumes` block in cloud_run.tf), authenticated by the
    # runtime service account's `roles/cloudsql.client` grant in iam.tf, not
    # by network path. No `authorized_networks` are added, so the instance
    # has no open inbound access.
    #
    # The alternative — a private IP plus a Serverless VPC Access connector —
    # is the right call for a VPC-isolated client environment, but adds its
    # own hourly charge here for no real benefit at this scale.
    ip_configuration {
      ipv4_enabled = true
    }

    backup_configuration {
      enabled = true
    }
  }

  deletion_protection = false # flip to true once this is more than a demo
}

resource "google_sql_database" "app" {
  name     = "ragdemo"
  instance = google_sql_database_instance.postgres.name
}

resource "google_sql_user" "app" {
  name     = "app"
  instance = google_sql_database_instance.postgres.name
  password = random_password.db.result
}
