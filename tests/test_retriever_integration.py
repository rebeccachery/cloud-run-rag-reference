"""Integration tests that require a live Postgres + pgvector instance.

Run via `docker compose up -d db` locally, or automatically in CI against the
pgvector service container (see .github/workflows/ci.yml).
"""

from pathlib import Path

import psycopg
import pytest

from app.config import get_settings
from app.db import init_schema
from app.rag.ingest import ingest_file
from app.rag.retriever import retrieve

DOCS_DIR = Path(__file__).resolve().parents[1] / "data" / "docs"


def _db_available() -> bool:
    try:
        with psycopg.connect(get_settings().database_url, connect_timeout=2):
            return True
    except Exception:
        return False


pytestmark = pytest.mark.skipif(
    not _db_available(), reason="no reachable Postgres instance (set DATABASE_URL)"
)


@pytest.fixture(autouse=True)
def _clean_schema():
    init_schema()
    with psycopg.connect(get_settings().database_url, autocommit=True) as conn:
        conn.execute("TRUNCATE documents RESTART IDENTITY")
    yield


def test_retrieve_returns_relevant_chunk():
    ingest_file(DOCS_DIR / "polyflow.md")
    results = retrieve("What ASR models were benchmarked at Polyflow?", top_k=3)

    assert results
    assert any(r.source == "polyflow" for r in results)
    assert all(0.0 <= r.score <= 1.0001 for r in results)


def test_retrieve_respects_top_k():
    ingest_file(DOCS_DIR / "polyflow.md")
    ingest_file(DOCS_DIR / "founder-os.md")
    results = retrieve("agents", top_k=1)
    assert len(results) == 1
