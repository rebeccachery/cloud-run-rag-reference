# Polyflow

Speech infrastructure for under-resourced languages, starting with Haitian Creole.

**Problem:** speech AI largely skips under-resourced languages like Haitian Creole, so learners, educators, and
evaluators lack usable tools and benchmarks.

**What was built:** an AI speech evaluation platform combining dataset infrastructure, model benchmarking, and
product surfaces. `polyflow-eval` is a Python package (Pydantic, CLI, pytest, GitHub Actions across Python
3.10–3.13) with synthetic task generation, 12 dataset integrity/leakage/provenance checks, human-in-the-loop
routing for uncertain items, and pluggable model/agent adapters. The project curated 4,485 real-audio Haitian
Creole ASR tasks with speaker/sentence-disjoint splits and benchmarked 7 open ASR models on 680 held-out clips,
using speaker-bootstrapped 95% confidence intervals (Meta MMS-1b-all: 15.5% WER vs. 51.8% for the best Whisper
variant), catching 2 contaminated models via manual reference checks. An earlier product phase shipped a
TypeScript Turborepo app (Next.js, Hono, PostgreSQL/Drizzle, Redis, Clerk) with browser audio capture, Whisper
ASR, and an AI gateway enforcing retries, timeouts, quotas, and circuit breaking. The consumer-facing piece, Echo,
is an AI pronunciation coach validated through 8+ user interviews and a 1,000+ person waitlist with 42% organic
referrals.

**Learned:** product demand shows up when you talk to learners and educators directly, then ship something they
can try — and rigorous, bootstrapped evaluation is what separates a believable model benchmark from a marketing
claim.

**Stack:** Python, Pydantic, pytest, GitHub Actions, FastAPI, Next.js, Hono, PostgreSQL, Drizzle, Redis, Clerk,
Whisper, Meta MMS.
