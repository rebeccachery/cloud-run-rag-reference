# Ask About Rebecca

A small retrieval-augmented chat app over my resume and project write-ups, built as a reference for the
deployment pipeline underneath it — Terraform-provisioned GCP infra, keyless CI/CD, and a Postgres/pgvector
retrieval layer — as much as for the chat feature itself. See [`docs/architecture.md`](docs/architecture.md)
for the full design write-up, diagrams, and trade-offs.

```mermaid
flowchart LR
    U[Browser] --> CR[Cloud Run: FastAPI]
    CR --> SQL[(Cloud SQL\nPostgres + pgvector)]
    CR --> LLM[Claude API]
```

## Stack

FastAPI · sentence-transformers (local embeddings) · PostgreSQL + pgvector · Anthropic Claude (streaming) ·
Docker · Terraform · GitHub Actions · Cloud Run

## Run it locally

```bash
cp .env.example .env            # add your ANTHROPIC_API_KEY, or leave blank to see raw retrieval only
docker compose up --build
python scripts/ingest.py        # one-time: embed and load data/docs/*.md into Postgres
```

Then open http://localhost:8080 and ask it something like *"What did she build at Polyflow?"* or *"What's her
Terraform experience?"*

### Running without Docker

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
docker compose up -d db          # just the database
python scripts/ingest.py
uvicorn app.main:app --reload --port 8080
```

### Tests

```bash
ruff check app tests scripts
pytest tests/ -v                 # DB-dependent tests skip automatically if no Postgres is reachable
```

## Deploying to Cloud Run

See [`infra/README.md`](infra/README.md) — `terraform apply` provisions everything (Cloud Run, Cloud SQL,
Artifact Registry, Secret Manager, IAM), and `.github/workflows/deploy.yml` handles build-and-deploy on every
push to `main` via Workload Identity Federation (no service-account key stored anywhere).

## Why this exists

This started as an empty placeholder repo. Rather than fill it with another generic demo, I used it to build and
prove out the specific pieces my other projects' write-ups claimed but didn't show: Terraform-driven
infrastructure-as-code, a real CI/CD deploy pipeline to Cloud Run, and a vector-retrieval (RAG) pattern, rather
than only LLM tool-calling. The rest of my work — eval rigor, product discovery, multi-agent orchestration — is
at [rebecca-chery-portfolio.vercel.app](https://rebecca-chery-portfolio.vercel.app) and
[github.com/rebeccachery](https://github.com/rebeccachery).
