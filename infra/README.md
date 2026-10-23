# Infrastructure

Terraform for deploying the app to Cloud Run: Artifact Registry, Cloud SQL for Postgres (pgvector), Secret
Manager, a least-privilege runtime service account, private VPC networking, and the Cloud Run service itself.

## One-time setup

```bash
gcloud auth application-default login
gcloud services enable run.googleapis.com sqladmin.googleapis.com \
  secretmanager.googleapis.com artifactregistry.googleapis.com \
  servicenetworking.googleapis.com vpcaccess.googleapis.com \
  --project YOUR_PROJECT_ID
```

Recommended: uncomment the `backend "gcs"` block in `versions.tf` and point it at a state bucket you control, so
state isn't just a file on a laptop.

## First apply

```bash
cd infra
terraform init
cp environments/dev.tfvars.example environments/dev.tfvars   # fill in project_id
export TF_VAR_anthropic_api_key="sk-ant-..."
terraform plan  -var-file=environments/dev.tfvars
terraform apply -var-file=environments/dev.tfvars
```

The first apply deploys a Cloud Run revision running the Google-provided `cloudrun/container/hello` placeholder
image (see `variables.tf`), because Artifact Registry doesn't have a real image yet. CI replaces it with the
real build on the next push to `main` (see `.github/workflows/deploy.yml`) via:

```bash
gcloud run deploy ask-about-rebecca \
  --image "$REGION-docker.pkg.dev/$PROJECT_ID/ask-about-rebecca-repo/app:$GIT_SHA" \
  --region "$REGION"
```

Terraform is deliberately configured (`lifecycle.ignore_changes` on the container image, in `cloud_run.tf`) to
leave that CI-deployed image alone on later `terraform apply` runs — Terraform owns the infrastructure shape,
CI owns which build is live.

## Rollback

Cloud Run keeps every revision. To roll back instantly without touching Terraform or CI:

```bash
gcloud run services update-traffic ask-about-rebecca --to-revisions=PREVIOUS_REVISION=100 --region "$REGION"
```

## Cost (very rough, `us-central1`, light personal-portfolio traffic)

| Resource | Config | Approx. monthly |
|---|---|---|
| Cloud Run | 0 min instances, scales to zero | **$0** (always-free tier covers this traffic level) |
| Artifact Registry | a few hundred MB of images | **$0** (first 0.5 GB free) |
| Secret Manager | 2 secrets, low access volume | **$0** (first 6 versions / 10k accesses free) |
| Cloud SQL | `db-f1-micro`, 1 vCPU shared, ~10 GB storage | **~$8–10**, billed hourly while running |

Cloud Run, Artifact Registry, and Secret Manager are genuinely free at this scale — Cloud SQL is the only
line item with no free tier at all, and it bills for every hour the instance exists and is running, whether
or not it's serving traffic.

**To get as close to $0 as possible:**

- Stop the instance between demos — compute billing stops immediately, only the ~$0.20/month of storage
  keeps accruing:
  ```bash
  gcloud sql instances patch ask-about-rebecca-db --activation-policy=NEVER
  # and to start it again before a demo:
  gcloud sql instances patch ask-about-rebecca-db --activation-policy=ALWAYS
  ```
- Or don't run `terraform apply` for Cloud SQL at all. `terraform plan` (free, no resources created) is
  itself evidence the IaC is correct — a reviewer reading this repo doesn't need a live URL to see that the
  Terraform is right, and `docker compose up` gives a fully working local demo with zero cloud cost.
- An earlier version of this file wired Cloud SQL through a private IP and a Serverless VPC Access
  connector, which carries its own hourly charge on top of the above with no benefit at this scale. It's
  been replaced with Cloud Run's native Cloud SQL connection (a Unix-socket tunnel, see the `volumes` block
  in `cloud_run.tf`), which has no extra networking cost.

## Teardown

```bash
terraform destroy -var-file=environments/dev.tfvars
```
