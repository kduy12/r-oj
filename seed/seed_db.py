"""Seed all 300 curated R problems into SQLite or PostgreSQL (idempotent, zero-R required)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.config import Config
from app.db import connect_db, init_db
from seed.packs import (
    p01_base_r,
    p02_import_export,
    p03_dplyr,
    p04_cleaning,
    p05_pivot_join,
    p06_ggplot2,
    p07_functional_purrr,
    p08_stats_ml,
)


def collect_all_problems() -> list[dict]:
    packs = [
        p01_base_r,
        p02_import_export,
        p03_dplyr,
        p04_cleaning,
        p05_pivot_join,
        p06_ggplot2,
        p07_functional_purrr,
        p08_stats_ml,
    ]
    all_probs = []
    for mod in packs:
        all_probs.extend(mod.build_problems())
    return all_probs


def seed_database(db_path: Path | None = None, database_url: str | None = None) -> int:
    db_path = db_path or Config.DB_PATH
    database_url = Config.DATABASE_URL if database_url is None else database_url

    init_db(
        db_path,
        database_url=database_url,
        admin_username=Config.ADMIN_USERNAME,
        admin_password=Config.ADMIN_PASSWORD,
    )

    problems = collect_all_problems()
    codes = [p["code"] for p in problems]
    slugs = [p["slug"] for p in problems]
    assert len(codes) == len(set(codes)), "Duplicate problem codes found!"
    assert len(slugs) == len(set(slugs)), "Duplicate problem slugs found!"

    conn = connect_db(db_path, database_url=database_url)
    try:
        for p in problems:
            conn.execute(
                """
                INSERT INTO problems (
                    code, slug, title, topic, difficulty, status,
                    description_md, hint_md, starter_code, reference_solution,
                    grader_type, grader_config_json, checker_code, dataset_name, time_limit_sec
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(code) DO UPDATE SET
                    slug = excluded.slug,
                    title = excluded.title,
                    topic = excluded.topic,
                    difficulty = excluded.difficulty,
                    status = excluded.status,
                    description_md = excluded.description_md,
                    hint_md = excluded.hint_md,
                    starter_code = excluded.starter_code,
                    reference_solution = excluded.reference_solution,
                    grader_type = excluded.grader_type,
                    grader_config_json = excluded.grader_config_json,
                    checker_code = excluded.checker_code,
                    dataset_name = excluded.dataset_name,
                    time_limit_sec = excluded.time_limit_sec,
                    updated_at = CURRENT_TIMESTAMP
                """,
                (
                    p["code"],
                    p["slug"],
                    p["title"],
                    p["topic"],
                    p["difficulty"],
                    p["status"],
                    p["description_md"],
                    p["hint_md"],
                    p["starter_code"],
                    p["reference_solution"],
                    p["grader_type"],
                    json.dumps(p["grader_config"], ensure_ascii=False),
                    p["checker_code"],
                    p["dataset_name"],
                    p["time_limit_sec"],
                ),
            )
        conn.commit()
    finally:
        conn.close()

    target = "PostgreSQL" if conn.is_postgres else str(db_path)
    print(f"Seeded {len(problems)} problems into {target}.")
    return len(problems)


if __name__ == "__main__":
    seed_database()
