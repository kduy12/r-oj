#!/usr/bin/env bash
set -euo pipefail

mkdir -p "${DATA_DIR:-/app/data}"

# Idempotently initialize schema and seed 300 problems (SQLite or PostgreSQL)
python seed/seed_db.py

exec gunicorn --workers 2 --threads 4 --timeout 30 --bind "0.0.0.0:${PORT:-5000}" "app:create_app()"
