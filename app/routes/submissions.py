import json
from flask import Blueprint, abort, render_template, request
from flask_login import current_user, login_required
from app.db import get_db

submissions_bp = Blueprint("submissions", __name__)

PER_PAGE = 30


@submissions_bp.route("/submissions")
@login_required
def list_submissions():
    db = get_db()
    scope = request.args.get("scope", "mine")
    verdict = request.args.get("verdict", "").strip()
    problem_q = request.args.get("problem", "").strip()
    page = max(1, request.args.get("page", 1, type=int))

    where = ["1=1"]
    params: list = []

    if scope != "all":
        where.append("s.user_id = ?")
        params.append(current_user.id)
    if verdict in ("AC", "WA", "RE", "TLE", "SE"):
        where.append("s.verdict = ?")
        params.append(verdict)
    if problem_q:
        where.append("(LOWER(p.code) LIKE LOWER(?) OR LOWER(p.title) LIKE LOWER(?))")
        like_p = f"%{problem_q}%"
        params.extend([like_p, like_p])

    where_sql = " AND ".join(where)
    total = db.execute(
        f"""
        SELECT COUNT(*) AS cnt
        FROM submissions s
        JOIN problems p ON p.id = s.problem_id
        WHERE {where_sql}
        """,
        params,
    ).fetchone()["cnt"]
    total_pages = max(1, (total + PER_PAGE - 1) // PER_PAGE)
    page = min(page, total_pages)
    offset = (page - 1) * PER_PAGE

    rows = db.execute(
        f"""
        SELECT s.id, s.verdict, s.message, s.runtime_ms, s.created_at, s.user_id,
               u.username, p.code AS problem_code, p.slug AS problem_slug, p.title AS problem_title
        FROM submissions s
        JOIN users u ON u.id = s.user_id
        JOIN problems p ON p.id = s.problem_id
        WHERE {where_sql}
        ORDER BY s.id DESC
        LIMIT ? OFFSET ?
        """,
        params + [PER_PAGE, offset],
    ).fetchall()

    return render_template(
        "submissions.html",
        submissions=rows,
        scope=scope,
        selected_verdict=verdict,
        problem_q=problem_q,
        page=page,
        total_pages=total_pages,
        total=total,
    )


@submissions_bp.route("/submissions/<int:sub_id>")
@login_required
def submission_detail(sub_id: int):
    db = get_db()
    sub = db.execute(
        """
        SELECT s.*, u.username, p.code AS problem_code, p.slug AS problem_slug, p.title AS problem_title, p.topic
        FROM submissions s
        JOIN users u ON u.id = s.user_id
        JOIN problems p ON p.id = s.problem_id
        WHERE s.id = ?
        """,
        (sub_id,),
    ).fetchone()
    if not sub:
        abort(404)

    can_view_code = (sub["user_id"] == current_user.id) or current_user.is_admin
    try:
        details = json.loads(sub["details_json"] or "{}")
    except json.JSONDecodeError:
        details = {}

    return render_template(
        "submission_detail.html",
        sub=sub,
        details=details,
        can_view_code=can_view_code,
    )
