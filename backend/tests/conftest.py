"""Pytest configuration and MySQL test-database fixtures."""
import os
from pathlib import Path
from alembic import command
from alembic.config import Config
import pytest
from fastapi.testclient import TestClient

from app.core.settings import _load_dotenv_if_present

_load_dotenv_if_present()

TEST_DB_URL = os.getenv("TEST_DATABASE_URL", "").strip()
if not TEST_DB_URL:
    raise RuntimeError(
        "TEST_DATABASE_URL must be set in environment or backend/.env to run backend tests."
    )

os.environ["DATABASE_URL"] = TEST_DB_URL
os.environ["APP_ENV"] = "test"
os.environ["JWT_SECRET"] = "test-secret-key-at-least-32-bytes-long!"
os.environ.setdefault("JWT_EXPIRE_MINUTES", "60")
os.environ.setdefault("CORS_ORIGINS", "http://127.0.0.1:5500,http://localhost:5500")

from app.main import app  # noqa: E402
from app.scripts.seed import reset_seed  # noqa: E402


def get_alembic_config() -> Config:
    """Returns Alembic Config pointed at backend/alembic.ini and TEST_DATABASE_URL."""
    backend_dir = Path(__file__).resolve().parents[1]
    cfg = Config(str(backend_dir / "alembic.ini"))
    cfg.set_main_option("script_location", str(backend_dir / "migrations"))
    cfg.set_main_option("sqlalchemy.url", TEST_DB_URL)
    return cfg


@pytest.fixture(scope="session", autouse=True)
def migrate_test_database() -> None:
    """Builds the test schema through Alembic migrations once per test session."""
    cfg = get_alembic_config()
    command.upgrade(cfg, "head")
    reset_seed()


@pytest.fixture(autouse=True)
def reset_between_tests() -> None:
    """Reloads the deterministic seed via /dev/reset before each test."""
    with TestClient(app) as client:
        response = client.post("/dev/reset")
        assert response.status_code == 200
