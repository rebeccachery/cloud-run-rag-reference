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
| Cloud Run | 0 min instances, scales to zero | $0–2 |
| Cloud SQL | `db-f1-micro`, 1 vCPU shared | ~$8–10 |
| Artifact Registry | a few hundred MB of images | <$1 |
| Secret Manager | 2 secrets, low access volume | <$1 |

Total: roughly $10–15/month idling, the Cloud SQL instance being the dominant cost. Set `min_instances = 0`
(the default) and stop the Cloud SQL instance (`gcloud sql instances patch ... --activation-policy=NEVER`)
between demos to cut this further.

## Teardown

```bash
terraform destroy -var-file=environments/dev.tfvars
```
