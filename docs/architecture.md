# Architecture

## What this is

A deliberately small retrieval-augmented chat app — "ask about Rebecca's work" — where the actual point is the
deployment pipeline underneath it: Terraform-provisioned infra, keyless CI/CD to Cloud Run, and a Postgres/pgvector
retrieval layer, rather than the chat feature itself.

## Request flow

```mermaid
flowchart LR
    U[Browser] -->|POST /api/chat| CR[Cloud Run: FastAPI]
    CR -->|embed query| EMB[sentence-transformers\nin-process, CPU]
    CR -->|cosine search over\npgvector embeddings| SQL[(Cloud SQL\nPostgres 16 + pgvector)]
    CR -->|context + question,\nstreamed response| LLM[Anthropic API\nClaude]
    LLM -->|token stream| CR
    CR -->|SSE/text stream| U
```

Retrieval is a single cosine-distance query (`embedding <=> query_vector` via the HNSW index in `app/db.py`) —
no reranking, no agentic tool loop. The eval-heavy, agentic patterns already live in `polyflow-eval` and Founder
OS; this project intentionally isolates the deploy/infra problem instead of re-proving the eval story.

## Deploy flow

```mermaid
flowchart LR
    PR[Pull request] -->|ci.yml| T1[Lint + pytest\nagainst a pgvector\nservice container]
    M[Push to main] -->|deploy.yml| B[Build image]
    B --> AR[(Artifact Registry)]
    AR --> D[gcloud run deploy]
    D --> S[Smoke test:\nGET /api/health]
```

CI and deploy are deliberately separate workflows: every PR is linted, tested against a *real* pgvector
instance (not mocked), and Docker-built, without needing any cloud credentials. Only a push to `main` touches
GCP, authenticated via Workload Identity Federation — no service-account JSON key is ever stored as a GitHub
secret.

## Key decisions and trade-offs

- **Cloud Run over GKE.** This workload is one stateless container with bursty, low-volume traffic. GKE's
  control-plane and operational overhead buys nothing here; Cloud Run's scale-to-zero does. The trade-off is
  less control over networking/sidecars — acceptable for this scope, worth revisiting if the service grows
  multiple cooperating containers.
- **Cloud SQL (managed Postgres + pgvector) over a self-hosted vector DB.** One fewer moving part to operate,
  and pgvector is expressive enough for exact/HNSW cosine search at this corpus size (a few hundred chunks).
  A dedicated vector DB (Pinecone, Weaviate, Qdrant) would only pay for itself past roughly 1M+ vectors or when
  filtering/metadata needs outgrow SQL's `WHERE` clause.
- **Local sentence-transformers embeddings over an embeddings API.** Removes a third external dependency
  (beyond Anthropic + Postgres) and a per-query cost; the trade-off is a larger container image and a slower
  cold start (the model has to load into memory), which is why `resources.limits.memory` is set to 1Gi and
  `min_instances` defaults to 0 rather than relying on an always-warm instance.
- **Workload Identity Federation over a service-account key.** A JSON key is a long-lived credential sitting in
  GitHub Secrets; WIF issues short-lived tokens scoped to a specific repo/branch and nothing to rotate or leak.
  More setup friction once, no standing secret afterward.
- **Terraform owns shape, CI owns the running image.** `cloud_run.tf` has `lifecycle.ignore_changes` on the
  container image specifically so a later `terraform apply` (e.g. bumping `max_instances`) can't silently roll
  the live deployment back to the placeholder image. This is the same pattern used to keep GitOps and
  infra-as-code from fighting each other in a real platform team.

## Rollback

Cloud Run keeps prior revisions. Reverting traffic to the last known-good one takes one command and no
redeploy:

```bash
gcloud run services update-traffic ask-about-rebecca --to-revisions=PREVIOUS_REVISION=100 --region us-central1
```

## Cost

See [`infra/README.md`](../infra/README.md#cost-very-rough-us-central1-light-personal-portfolio-traffic) for the
line-item estimate — roughly $10-15/month idling, dominated by the Cloud SQL instance, and reducible further by
stopping it between demos.

## What's intentionally out of scope

- Reranking or hybrid (keyword + vector) search — the corpus is small enough that plain cosine similarity over
  all chunks is already precise.
- Multi-tenant auth — this is a single-purpose public demo, not a product.
- A second environment (staging) wired into CI — `infra/environments/` shows the pattern (`dev.tfvars`,
  `prod.tfvars`) without paying to run both continuously.
