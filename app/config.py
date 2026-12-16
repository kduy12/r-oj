import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


class Config:
    BASE_DIR = BASE_DIR
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-r-oj-secret-change-in-prod")

    # Local SQLite fallback when DATABASE_URL is not set
    DATABASE_URL = os.getenv("DATABASE_URL", "").strip()
    DATA_DIR = Path(os.getenv("DATA_DIR", str(BASE_DIR / "data"))).resolve()
    DB_PATH = DATA_DIR / "oj.db"

    # Datasets bundled directly in repo (79.6 KB) — no R needed on server!
    DATASETS_DIR = BASE_DIR / "seed" / "datasets"

    DEFAULT_TIME_LIMIT = max(5, int(os.getenv("DEFAULT_TIME_LIMIT", "15")))

    ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin123")
    INVITE_CODE = os.getenv("INVITE_CODE", "HOC-R-2026").strip()

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
