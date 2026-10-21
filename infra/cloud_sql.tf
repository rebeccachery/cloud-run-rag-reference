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
    ip_configuration {
      ipv4_enabled = false
      # Cloud Run connects over the private service networking path rather
      # than a public IP, via the Cloud SQL Auth Proxy sidecar Cloud Run
      # manages automatically when `cloud_sql_instances` is set below.
      private_network = google_service_networking_connection.private_vpc_connection.network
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

# --- private networking plumbing for the Cloud SQL private IP above ---

resource "google_compute_network" "vpc" {
  name                    = "${var.service_name}-vpc"
  auto_create_subnetworks = true
}

resource "google_compute_global_address" "private_ip_range" {
  name          = "${var.service_name}-private-ip"
  purpose       = "VPC_PEERING"
  address_type  = "INTERNAL"
  prefix_length = 16
  network       = google_compute_network.vpc.id
}

resource "google_service_networking_connection" "private_vpc_connection" {
  network                 = google_compute_network.vpc.id
  service                 = "servicenetworking.googleapis.com"
  reserved_peering_ranges = [google_compute_global_address.private_ip_range.name]
}

resource "google_vpc_access_connector" "connector" {
  name          = "${var.service_name}-vpc-conn"
  region        = var.region
  network       = google_compute_network.vpc.name
  ip_cidr_range = "10.8.0.0/28"
}
