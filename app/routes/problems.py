import base64
import json
import re
from pathlib import Path
from flask import Blueprint, abort, current_app, jsonify, render_template, request
from flask_login import current_user, login_required
from app.db import get_db
from app.services.markdown_render import render_markdown

problems_bp = Blueprint("problems", __name__)

PER_PAGE = 30

# Packages available as pre-compiled WASM binaries on repo.r-wasm.org used across the 300 problems
TIDYVERSE_CORE = [
    "dplyr", "tidyr", "ggplot2", "readr", "stringr", "forcats", "purrr", "lubridate", "tibble",
]
KNOWN_PACKAGES = set(TIDYVERSE_CORE) | {"jsonlite", "rpart", "scales"}


def _detect_required_packages(*texts: str, grader_type: str = "") -> list[str]:
    joined = "\n".join(t for t in texts if t)
    pkgs: set[str] = {"jsonlite"}  # always needed by webr_harness.R
    if grader_type == "ggplot":
        pkgs.add("ggplot2")
    if re.search(r"\blibrary\s*\(\s*['\"]?tidyverse['\"]?\s*\)", joined):
        pkgs.update(TIDYVERSE_CORE)
    for m in re.findall(r"\blibrary\s*\(\s*['\"]?([A-Za-z0-9_.]+)['\"]?\s*\)", joined):
        if m in KNOWN_PACKAGES:
            pkgs.add(m)
    for m in re.findall(r"\b([A-Za-z0-9_.]+)::", joined):
        if m in KNOWN_PACKAGES:
            pkgs.add(m)
    # Deterministic order: jsonlite first, then tidyverse core, then extras
    ordered = [p for p in ["jsonlite"] + TIDYVERSE_CORE + ["rpart", "scales"] if p in pkgs]
    return ordered


def _list_dataset_files(dataset_name: str) -> list[dict]:
    if not dataset_name:
        return []
    ds_dir = Path(current_app.config["DATASETS_DIR"]) / dataset_name
    if not ds_dir.exists() or not ds_dir.is_dir():
        return []
    files = []
    for item in sorted(ds_dir.rglob("*")):
        if item.is_file() and "hidden" not in item.relative_to(ds_dir).parts:
            rel = item.relative_to(ds_dir).as_posix()
            preview = ""
            if item.suffix.lower() in {".csv", ".tsv", ".txt", ".json"} and item.stat().st_size < 500_000:
                try:
                    lines = item.read_text(encoding="utf-8", errors="replace").splitlines()[:12]
                    preview = "\n".join(lines)
                except OSError:
                    preview = ""
            files.append({"path": f"data/{rel}", "size": item.stat().st_size, "preview": preview})
    return files


def _bundle_dataset_files(dataset_name: str) -> list[dict]:
    """Read public and hidden dataset files as base64 for webR VFS mounting."""
    if not dataset_name:
        return []
    ds_dir = Path(current_app.config["DATASETS_DIR"]) / dataset_name
    if not ds_dir.exists() or not ds_dir.is_dir():
        return []
    bundled = []
    for item in sorted(ds_dir.rglob("*")):
        if not item.is_file():
            continue
        rel_parts = item.relative_to(ds_dir).parts
        is_hidden = "hidden" in rel_parts
        rel_posix = item.relative_to(ds_dir).as_posix()
        vfs_path = rel_posix if is_hidden else f"data/{rel_posix}"
        bundled.append(
            {
                "path": vfs_path,
                "hidden": is_hidden,
                "b64": base64.b64encode(item.read_bytes()).decode("ascii"),
            }
        )
    return bundled


@problems_bp.route("/problems")
@login_required
def list_problems():
    db = get_db()
    uid = current_user.id

    q = request.args.get("q", "").strip()
    topic = request.args.get("topic", "").strip()
    difficulty = request.args.get("difficulty", "").strip()
    status_filter = request.args.get("status", "").strip()
    grader = request.args.get("grader", "").strip()
    page = max(1, request.args.get("page", 1, type=int))

    where_clauses = ["p.status = 'published'"]
    params: list = [uid]

    if q:
        where_clauses.append("(LOWER(p.title) LIKE LOWER(?) OR LOWER(p.code) LIKE LOWER(?) OR LOWER(p.topic) LIKE LOWER(?))")
        like_q = f"%{q}%"
        params.extend([like_q, like_q, like_q])
    if topic:
        where_clauses.append("p.topic = ?")
        params.append(topic)
    if difficulty in ("easy", "medium", "hard"):
        where_clauses.append("p.difficulty = ?")
        params.append(difficulty)
    if grader:
        where_clauses.append("p.grader_type = ?")
        params.append(grader)

    base_sql = f"""
        FROM problems p
        LEFT JOIN (
            SELECT problem_id,
                   MAX(CASE WHEN verdict = 'AC' THEN 1 ELSE 0 END) AS is_solved,
                   COUNT(*) AS attempt_count
            FROM submissions
            WHERE user_id = ?
            GROUP BY problem_id
        ) us ON us.problem_id = p.id
        LEFT JOIN (
            SELECT problem_id, COUNT(DISTINCT user_id) AS solvers
            FROM submissions
            WHERE verdict = 'AC'
            GROUP BY problem_id
        ) gs ON gs.problem_id = p.id
        WHERE {' AND '.join(where_clauses)}
    """

    if status_filter == "solved":
        base_sql += " AND COALESCE(us.is_solved, 0) = 1"
    elif status_filter == "attempted":
        base_sql += " AND COALESCE(us.is_solved, 0) = 0 AND COALESCE(us.attempt_count, 0) > 0"
    elif status_filter == "unsolved":
        base_sql += " AND COALESCE(us.is_solved, 0) = 0"

    total_count = db.execute(f"SELECT COUNT(*) AS cnt {base_sql}", params).fetchone()["cnt"]
    total_pages = max(1, (total_count + PER_PAGE - 1) // PER_PAGE)
    page = min(page, total_pages)
    offset = (page - 1) * PER_PAGE

    rows = db.execute(
        f"""
        SELECT p.id, p.code, p.slug, p.title, p.topic, p.difficulty, p.grader_type,
               COALESCE(us.is_solved, 0) AS is_solved,
               COALESCE(us.attempt_count, 0) AS attempt_count,
               COALESCE(gs.solvers, 0) AS solvers
        {base_sql}
        ORDER BY p.code ASC
        LIMIT ? OFFSET ?
        """,
        params + [PER_PAGE, offset],
    ).fetchall()

    topics = [
        r["topic"]
        for r in db.execute(
            "SELECT topic FROM problems WHERE status = 'published' GROUP BY topic ORDER BY MIN(code) ASC"
        ).fetchall()
    ]

    return render_template(
        "problems.html",
        problems=rows,
        topics=topics,
        q=q,
        selected_topic=topic,
        selected_difficulty=difficulty,
        selected_status=status_filter,
        selected_grader=grader,
        page=page,
        total_pages=total_pages,
        total_count=total_count,
    )


@problems_bp.route("/problems/<slug>")
@login_required
def problem_detail(slug: str):
    db = get_db()
    problem = db.execute("SELECT * FROM problems WHERE slug = ?", (slug,)).fetchone()
    if not problem or (problem["status"] != "published" and not current_user.is_admin):
        abort(404)

    uid = current_user.id
    user_solved = (
        db.execute(
            "SELECT 1 FROM submissions WHERE user_id = ? AND problem_id = ? AND verdict = 'AC' LIMIT 1",
            (uid, problem["id"]),
        ).fetchone()
        is not None
    )

    last_sub = db.execute(
        "SELECT code, verdict, created_at FROM submissions WHERE user_id = ? AND problem_id = ? ORDER BY id DESC LIMIT 1",
        (uid, problem["id"]),
    ).fetchone()

    prev_prob = db.execute(
        "SELECT slug, code, title FROM problems WHERE status = 'published' AND code < ? ORDER BY code DESC LIMIT 1",
        (problem["code"],),
    ).fetchone()
    next_prob = db.execute(
        "SELECT slug, code, title FROM problems WHERE status = 'published' AND code > ? ORDER BY code ASC LIMIT 1",
        (problem["code"],),
    ).fetchone()

    desc_html = render_markdown(problem["description_md"])
    hint_html = render_markdown(problem["hint_md"]) if problem["hint_md"] else ""
    dataset_files = _list_dataset_files(problem["dataset_name"])

    return render_template(
        "problem_detail.html",
        problem=problem,
        desc_html=desc_html,
        hint_html=hint_html,
        dataset_files=dataset_files,
        user_solved=user_solved,
        last_sub=last_sub,
        prev_prob=prev_prob,
        next_prob=next_prob,
        show_reference=(user_solved or current_user.is_admin),
    )


@problems_bp.route("/api/problems/<slug>/bundle", methods=["GET"])
@login_required
def problem_bundle(slug: str):
    """Serve dataset files, grader config, and checker code for client-side webR execution."""
    db = get_db()
    problem = db.execute("SELECT * FROM problems WHERE slug = ?", (slug,)).fetchone()
    if not problem or (problem["status"] != "published" and not current_user.is_admin):
        return jsonify({"error": "Không tìm thấy bài tập."}), 404

    try:
        grader_config = json.loads(problem["grader_config_json"] or "{}")
    except json.JSONDecodeError:
        grader_config = {}

    required_packages = _detect_required_packages(
        problem["starter_code"] or "",
        problem["reference_solution"] or "",
        problem["checker_code"] or "",
        json.dumps(grader_config, ensure_ascii=False),
        grader_type=problem["grader_type"],
    )

    return jsonify(
        {
            "code": problem["code"],
            "slug": problem["slug"],
            "grader_type": problem["grader_type"],
            "grader_config": grader_config,
            "checker_code": problem["checker_code"] or "",
            "time_limit_sec": problem["time_limit_sec"] or current_app.config["DEFAULT_TIME_LIMIT"],
            "required_packages": required_packages,
            "dataset_files": _bundle_dataset_files(problem["dataset_name"] or ""),
        }
    )


@problems_bp.route("/api/problems/<slug>/submissions", methods=["POST"])
@login_required
def save_submission(slug: str):
    """Persist a client-side webR grading result to submissions and update progress."""
    db = get_db()
    problem = db.execute("SELECT * FROM problems WHERE slug = ?", (slug,)).fetchone()
    if not problem or (problem["status"] != "published" and not current_user.is_admin):
        return jsonify({"error": "Không tìm thấy bài tập."}), 404

    payload = request.get_json(silent=True) or {}
    code = str(payload.get("code", ""))[:100_000]
    verdict = str(payload.get("verdict", "SE")).upper()
    if verdict not in ("AC", "WA", "RE", "TLE", "SE"):
        return jsonify({"error": "Verdict không hợp lệ."}), 400

    message = str(payload.get("message", ""))[:2000]
    details = payload.get("details") if isinstance(payload.get("details"), dict) else {}
    try:
        runtime_ms = max(0, int(payload.get("runtime_ms", 0)))
    except (TypeError, ValueError):
        runtime_ms = 0
    stdout = str(payload.get("stdout", ""))[:65536]
    stderr = str(payload.get("stderr", ""))[:65536]

    submission_id = db.insert_returning_id(
        """
        INSERT INTO submissions (user_id, problem_id, code, verdict, message, details_json, runtime_ms, stdout, stderr, plot_filename)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, '')
        """,
        (
            current_user.id,
            problem["id"],
            code,
            verdict,
            message,
            json.dumps(details, ensure_ascii=False),
            runtime_ms,
            stdout,
            stderr,
        ),
    )
    db.commit()

    return jsonify(
        {
            "submission_id": submission_id,
            "verdict": verdict,
            "reference_solution": problem["reference_solution"] if (verdict == "AC" or current_user.is_admin) else "",
        }
    )
