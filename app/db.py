import sqlite3
from pathlib import Path
from typing import Any
from flask import current_app, g
from werkzeug.security import generate_password_hash


SCHEMA_SQLITE = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'learner' CHECK(role IN ('admin', 'learner')),
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS problems (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    code TEXT NOT NULL UNIQUE,
    slug TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    topic TEXT NOT NULL,
    difficulty TEXT NOT NULL CHECK(difficulty IN ('easy', 'medium', 'hard')),
    status TEXT NOT NULL DEFAULT 'published' CHECK(status IN ('draft', 'published', 'archived')),
    description_md TEXT NOT NULL,
    hint_md TEXT DEFAULT '',
    starter_code TEXT DEFAULT '',
    reference_solution TEXT DEFAULT '',
    grader_type TEXT NOT NULL CHECK(grader_type IN (
        'exact_output', 'numeric_tolerance', 'dataframe', 'ggplot', 'ml_metrics', 'custom_checker'
    )),
    grader_config_json TEXT NOT NULL DEFAULT '{}',
    checker_code TEXT DEFAULT '',
    dataset_name TEXT DEFAULT '',
    time_limit_sec INTEGER NOT NULL DEFAULT 15,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS submissions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    problem_id INTEGER NOT NULL,
    code TEXT NOT NULL,
    verdict TEXT NOT NULL CHECK(verdict IN ('AC', 'WA', 'RE', 'TLE', 'SE')),
    message TEXT DEFAULT '',
    details_json TEXT DEFAULT '{}',
    runtime_ms INTEGER DEFAULT 0,
    stdout TEXT DEFAULT '',
    stderr TEXT DEFAULT '',
    plot_filename TEXT DEFAULT '',
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (problem_id) REFERENCES problems(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_problems_status_topic_diff
    ON problems(status, topic, difficulty);

CREATE INDEX IF NOT EXISTS idx_submissions_user_problem_verdict
    ON submissions(user_id, problem_id, verdict);

CREATE INDEX IF NOT EXISTS idx_submissions_created
    ON submissions(created_at DESC);
"""

SCHEMA_POSTGRES_STMTS = [
    """
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        username TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        role TEXT NOT NULL DEFAULT 'learner' CHECK(role IN ('admin', 'learner')),
        created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS problems (
        id SERIAL PRIMARY KEY,
        code TEXT NOT NULL UNIQUE,
        slug TEXT NOT NULL UNIQUE,
        title TEXT NOT NULL,
        topic TEXT NOT NULL,
        difficulty TEXT NOT NULL CHECK(difficulty IN ('easy', 'medium', 'hard')),
        status TEXT NOT NULL DEFAULT 'published' CHECK(status IN ('draft', 'published', 'archived')),
        description_md TEXT NOT NULL,
        hint_md TEXT DEFAULT '',
        starter_code TEXT DEFAULT '',
        reference_solution TEXT DEFAULT '',
        grader_type TEXT NOT NULL CHECK(grader_type IN (
            'exact_output', 'numeric_tolerance', 'dataframe', 'ggplot', 'ml_metrics', 'custom_checker'
        )),
        grader_config_json TEXT NOT NULL DEFAULT '{}',
        checker_code TEXT DEFAULT '',
        dataset_name TEXT DEFAULT '',
        time_limit_sec INTEGER NOT NULL DEFAULT 15,
        created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS submissions (
        id SERIAL PRIMARY KEY,
        user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        problem_id INTEGER NOT NULL REFERENCES problems(id) ON DELETE CASCADE,
        code TEXT NOT NULL,
        verdict TEXT NOT NULL CHECK(verdict IN ('AC', 'WA', 'RE', 'TLE', 'SE')),
        message TEXT DEFAULT '',
        details_json TEXT DEFAULT '{}',
        runtime_ms INTEGER DEFAULT 0,
        stdout TEXT DEFAULT '',
        stderr TEXT DEFAULT '',
        plot_filename TEXT DEFAULT '',
        created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
    )
    """,
    "CREATE INDEX IF NOT EXISTS idx_problems_status_topic_diff ON problems(status, topic, difficulty)",
    "CREATE INDEX IF NOT EXISTS idx_submissions_user_problem_verdict ON submissions(user_id, problem_id, verdict)",
    "CREATE INDEX IF NOT EXISTS idx_submissions_created ON submissions(created_at DESC)",
]


def _qmark_to_percent_s(sql: str) -> str:
    """Convert SQLite '?' placeholders to PostgreSQL '%s' outside string literals."""
    out = []
    in_single = False
    i = 0
    n = len(sql)
    while i < n:
        ch = sql[i]
        if ch == "'":
            out.append(ch)
            if in_single and i + 1 < n and sql[i + 1] == "'":
                out.append("'")
                i += 2
                continue
            in_single = not in_single
        elif ch == "?" and not in_single:
            out.append("%s")
        elif ch == "%" and not in_single:
            out.append("%%")
        else:
            out.append(ch)
        i += 1
    return "".join(out)


class DBConn:
    """Minimal unified wrapper over sqlite3 and psycopg (PostgreSQL)."""

    def __init__(self, raw_conn: Any, is_postgres: bool):
        self.raw = raw_conn
        self.is_postgres = is_postgres

    def execute(self, sql: str, params: tuple | list = ()):
        if self.is_postgres:
            pg_sql = _qmark_to_percent_s(sql)
            return self.raw.execute(pg_sql, params)
        return self.raw.execute(sql, params)

    def insert_returning_id(self, sql: str, params: tuple | list = ()) -> int:
        if self.is_postgres:
            pg_sql = _qmark_to_percent_s(sql).rstrip().rstrip(";") + " RETURNING id"
            row = self.raw.execute(pg_sql, params).fetchone()
            return int(row["id"])
        cur = self.raw.execute(sql, params)
        return int(cur.lastrowid)

    def commit(self) -> None:
        self.raw.commit()

    def close(self) -> None:
        self.raw.close()


def is_postgres_url(database_url: str) -> bool:
    return database_url.startswith(("postgres://", "postgresql://"))


def connect_db(db_path: Path, database_url: str = "") -> DBConn:
    if is_postgres_url(database_url):
        import psycopg
        from psycopg.rows import dict_row

        url = database_url
        if url.startswith("postgres://"):
            url = "postgresql://" + url[len("postgres://") :]
        raw = psycopg.connect(url, row_factory=dict_row)
        return DBConn(raw, is_postgres=True)

    db_path.parent.mkdir(parents=True, exist_ok=True)
    raw = sqlite3.connect(str(db_path), timeout=30.0)
    raw.row_factory = sqlite3.Row
    raw.execute("PRAGMA journal_mode=WAL;")
    raw.execute("PRAGMA foreign_keys=ON;")
    raw.execute("PRAGMA synchronous=NORMAL;")
    return DBConn(raw, is_postgres=False)


def get_db() -> DBConn:
    if "db" not in g:
        g.db = connect_db(
            Path(current_app.config["DB_PATH"]),
            database_url=current_app.config.get("DATABASE_URL", ""),
        )
    return g.db


def close_db(e=None) -> None:
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db(
    db_path: Path,
    database_url: str = "",
    admin_username: str = "admin",
    admin_password: str = "admin123",
) -> None:
    conn = connect_db(db_path, database_url=database_url)
    try:
        if conn.is_postgres:
            for stmt in SCHEMA_POSTGRES_STMTS:
                conn.raw.execute(stmt)
        else:
            conn.raw.executescript(SCHEMA_SQLITE)

        row = conn.execute("SELECT COUNT(*) AS cnt FROM users").fetchone()
        if row["cnt"] == 0:
            conn.execute(
                "INSERT INTO users (username, password_hash, role) VALUES (?, ?, 'admin')",
                (admin_username, generate_password_hash(admin_password)),
            )
        conn.commit()
    finally:
        conn.close()
