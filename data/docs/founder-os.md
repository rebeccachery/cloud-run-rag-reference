# Founder OS

**Problem:** running a solo speech-AI startup means fundraising research, application tracking, and open-source
discovery are all manual and scattered across tabs.

**What was built:** an internal operating system of AI agents (funding scout, research, investors, CRM,
briefings) with search-provider fallback across Tavily, SerpAPI, and Google CSE, a measured ranking-evaluation
harness, and nightly jobs with rotating backups, unified in a single founder dashboard.

**Learned:** the same agent-orchestration patterns behind Polyflow's speech pipelines generalize cleanly to
founder-ops automation — multi-agent coordination is a reusable pattern, not a one-off.

**Stack:** Python, FastAPI, Next.js, SQLite, Ollama/OpenAI/Anthropic, GitHub Actions.
