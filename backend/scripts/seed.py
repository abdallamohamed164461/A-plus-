"""Standalone CLI entrypoint for idempotent database seeding."""
from pathlib import Path
import sys

BACKEND_ROOT = Path(__file__).resolve().parents[1]
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

from app.scripts.seed import seed_all  # noqa: E402


if __name__ == "__main__":
    seed_all()
    print("Seed completed successfully.")
