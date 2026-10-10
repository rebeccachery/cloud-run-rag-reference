import psycopg
import pytest
from fastapi.testclient import TestClient

from app.config import get_settings


def _db_available() -> bool:
    try:
        with psycopg.connect(get_settings().database_url, connect_timeout=2):
            return True
    except Exception:
        return False


pytestmark = pytest.mark.skipif(
    not _db_available(), reason="no reachable Postgres instance (set DATABASE_URL)"
)


def test_health_endpoint():
    from app.main import app

    with TestClient(app) as client:
        response = client.get("/api/health")
        assert response.status_code == 200
        body = response.json()
        assert body["status"] == "ok"
        assert "documents_indexed" in body


def test_index_serves_html():
    from app.main import app

    with TestClient(app) as client:
        response = client.get("/")
        assert response.status_code == 200
        assert b"Ask about Rebecca" in response.content
