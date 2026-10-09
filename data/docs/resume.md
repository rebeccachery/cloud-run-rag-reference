# Rebecca Chery — Background

Engineer and builder based in New York, NY (open to San Francisco). Contact: rebecca.rebeccachery.chery198@gmail.com,
linkedin.com/in/rebeccachery, github.com/rebeccachery, rebecca-chery-portfolio.vercel.app.

## Experience

### Polyflow — Founder / Founding Engineer (Apr 2026 – Present)
Evaluation service for speech and language AI in under-resourced languages, starting with Haitian Creole.

- Pivoted from a consumer language-learning app (1,000+ person waitlist) to speech/language AI evaluation after
  discovery with Haitian community organizations in Miami. Leads product, customer feedback loops, and engineering
  end to end.
- Built `polyflow-eval` (Python, Pydantic, CLI, pytest, GitHub Actions across Python 3.10–3.13) with synthetic task
  generation, 12 dataset integrity/leakage/provenance checks, human-in-the-loop routing for uncertain items, and
  pluggable model/agent adapters.
- Curated 4,485 real-audio Haitian Creole ASR tasks (16 kHz WAV, CMU corpus) with speaker/sentence-disjoint splits,
  manifests, hashes, and license metadata. Benchmarked 7 open ASR models on 680 held-out clips (speaker-bootstrap
  95% confidence intervals: Meta MMS-1b-all at 15.5% WER vs. 51.8% for the best Whisper variant), catching 2
  contaminated models via manual reference checks.
- Earlier built a TypeScript Turborepo app (Next.js, Hono, PostgreSQL/Drizzle, Redis, Clerk) with browser audio
  capture, Whisper ASR, and an AI gateway enforcing retries, timeouts, quotas, and circuit breaking.

### Consulting Clients, via TEKsystems & Upwork — Contract Software Engineer (Aug 2023 – Present)
Embedded directly with founders, product leads, and non-technical stakeholders across 15+ 0-to-1 and growth
engagements, running discovery to turn loosely defined needs into production full-stack, data, and LLM-powered
workflows, then de-risking handoffs with runbooks, CI/CD guardrails, and team training.

- E-Commerce SaaS: architected versioned REST APIs (Node.js, FastAPI) covering authentication, customer lifecycle
  events, and Stripe subscription billing, pairing idempotent webhook handling and retry/error recovery to reduce
  failed or duplicate events while cutting partner integration time by roughly 30%.
- E-Commerce SaaS: built a multi-step React and Node.js onboarding flow with token-based authentication and
  validation, reducing sign-up drop-off by 15%, alongside a real-time GCP admin portal for live KPIs, account
  controls, and self-serve refunds that cut support resolution time by 20%.
- RUXAILAB: designed a hybrid Kafka, MongoDB, and PostgreSQL event pipeline using batched writes for high-volume
  interaction logs, cutting write and query latency by 30%, and built a Python heat-map analytics engine (Pandas,
  Matplotlib, TensorFlow) that processes click, scroll, and hover telemetry to generate visual UX heat maps for
  product teams.
- RUXAILAB: built a Playwright and Axe-core CLI and headless-browser test runner inside CI/CD pipelines, wiring
  automated WCAG accessibility audits into developer alerts and tracking dashboards to block non-compliant UI
  changes before merge, catching 4 accessibility issues pre-release.

### WarnerMedia — Software Engineer Intern, Remote (Jun 2021 – Aug 2021)
Upgraded internal deployment tooling (AWS, Node.js/TypeScript, Python), enabling live branch builds and continuous
deployment for HBO Max teams and cutting deployment-request turnaround by 50+ minutes.

### Amazon / Amazon Music — Software Development Engineer Intern (2019 & 2020)
Shipped a send-to-curator playlist feature (+20% submissions) and built services for music-station performance
metrics in Java and MySQL.

## Education

University of California, Berkeley — B.S. Electrical Engineering and Computer Science, Aug 2023.
Regents' and Chancellor's Scholarship (full ride, top 1% of incoming class).

## Technical skills

- **Languages:** Python, TypeScript, JavaScript, SQL, Java, Go, Rust, C/C++
- **AI / ML:** Whisper, Meta MMS, Hugging Face, PyTorch, LLM tool use and structured outputs, OpenAI/Anthropic,
  WER/CER evaluation
- **Full stack:** Next.js, React, Tailwind CSS, Node.js, Hono, FastAPI, REST APIs, webhooks, Stripe
- **Data:** PostgreSQL (Drizzle), Redis, Kafka, MongoDB, MySQL, SQLite, pgvector, Pandas, Pydantic
- **Infrastructure:** Docker, Kubernetes, GCP, AWS, Terraform, GitHub Actions CI/CD, OpenTelemetry, Playwright,
  pytest, Turborepo
