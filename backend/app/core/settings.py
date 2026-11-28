"""Environment-driven backend configuration (reads OS env and optional backend/.env)."""
from dataclasses import dataclass
import os
from pathlib import Path


def _load_dotenv_if_present() -> None:
    """Loads key=value pairs from backend/.env into os.environ without overwriting."""
    env_path = Path(__file__).resolve().parents[2] / ".env"
    if not env_path.is_file():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key:
            os.environ.setdefault(key, value)


def _require_env(name: str) -> str:
    """Returns a non-empty environment variable or raises a clear startup error."""
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(
            f"Missing required environment variable '{name}'. "
            "Set it in the environment or in backend/.env (see backend/.env.example)."
        )
    return value


def _build_settings() -> "Settings":
    """Validates and constructs immutable application settings."""
    _load_dotenv_if_present()
    app_env = _require_env("APP_ENV")
    database_url = _require_env("DATABASE_URL")
    test_database_url = os.getenv("TEST_DATABASE_URL", "").strip() or None
    jwt_secret = _require_env("JWT_SECRET")
    if app_env != "test" and len(jwt_secret.encode("utf-8")) < 32:
        raise RuntimeError(
            "JWT_SECRET must be at least 32 bytes long when APP_ENV is not 'test'."
        )
    jwt_expire_minutes = int(_require_env("JWT_EXPIRE_MINUTES"))
    cors_raw = _require_env("CORS_ORIGINS")
    cors_origins = tuple(origin.strip() for origin in cors_raw.split(",") if origin.strip())
    return Settings(
        database_url=database_url,
        test_database_url=test_database_url,
        jwt_secret=jwt_secret,
        jwt_expire_minutes=jwt_expire_minutes,
        app_env=app_env,
        cors_origins=cors_origins,
    )


@dataclass(frozen=True)
class Settings:
    """Holds validated environment-driven runtime settings."""
    database_url: str
    test_database_url: str | None
    jwt_secret: str
    jwt_expire_minutes: int
    app_env: str
    cors_origins: tuple[str, ...]


settings = _build_settings()
