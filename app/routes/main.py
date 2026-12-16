from flask import Blueprint, render_template
from flask_login import current_user, login_required
from app.db import get_db

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
@login_required
def dashboard():
    db = get_db()
    uid = current_user.id

    totals = db.execute(
        """
        SELECT
            COUNT(p.id) AS total_problems,
            SUM(CASE WHEN EXISTS (
                SELECT 1 FROM submissions s
                WHERE s.problem_id = p.id AND s.user_id = ? AND s.verdict = 'AC'
            ) THEN 1 ELSE 0 END) AS solved_problems,
            SUM(CASE WHEN NOT EXISTS (
                SELECT 1 FROM submissions s
                WHERE s.problem_id = p.id AND s.user_id = ? AND s.verdict = 'AC'
            ) AND EXISTS (
                SELECT 1 FROM submissions s2
                WHERE s2.problem_id = p.id AND s2.user_id = ?
            ) THEN 1 ELSE 0 END) AS attempted_problems
        FROM problems p
        WHERE p.status = 'published'
        """,
        (uid, uid, uid),
    ).fetchone()

    total_problems = totals["total_problems"] or 0
    solved_problems = totals["solved_problems"] or 0
    attempted_problems = totals["attempted_problems"] or 0
    completion_pct = round((solved_problems / total_problems) * 100, 1) if total_problems else 0.0

    total_subs = db.execute(
        "SELECT COUNT(*) AS cnt FROM submissions WHERE user_id = ?", (uid,)
    ).fetchone()["cnt"]

    diff_stats = db.execute(
        """
        SELECT
            p.difficulty,
            COUNT(p.id) AS total,
            SUM(CASE WHEN EXISTS (
                SELECT 1 FROM submissions s
                WHERE s.problem_id = p.id AND s.user_id = ? AND s.verdict = 'AC'
            ) THEN 1 ELSE 0 END) AS solved
        FROM problems p
        WHERE p.status = 'published'
        GROUP BY p.difficulty
        """,
        (uid,),
    ).fetchall()
    diff_map = {r["difficulty"]: {"total": r["total"], "solved": r["solved"] or 0} for r in diff_stats}
    for d in ("easy", "medium", "hard"):
        diff_map.setdefault(d, {"total": 0, "solved": 0})

    topic_stats = db.execute(
        """
        SELECT
            p.topic,
            COUNT(p.id) AS total,
            SUM(CASE WHEN EXISTS (
                SELECT 1 FROM submissions s
                WHERE s.problem_id = p.id AND s.user_id = ? AND s.verdict = 'AC'
            ) THEN 1 ELSE 0 END) AS solved
        FROM problems p
        WHERE p.status = 'published'
        GROUP BY p.topic
        ORDER BY MIN(p.code) ASC
        """,
        (uid,),
    ).fetchall()

    recent_subs = db.execute(
        """
        SELECT s.id, s.verdict, s.runtime_ms, s.created_at, p.code AS problem_code, p.slug, p.title
        FROM submissions s
        JOIN problems p ON p.id = s.problem_id
        WHERE s.user_id = ?
        ORDER BY s.created_at DESC, s.id DESC
        LIMIT 8
        """,
        (uid,),
    ).fetchall()

    return render_template(
        "dashboard.html",
        total_problems=total_problems,
        solved_problems=solved_problems,
        attempted_problems=attempted_problems,
        completion_pct=completion_pct,
        total_subs=total_subs,
        diff_map=diff_map,
        topic_stats=topic_stats,
        recent_subs=recent_subs,
    )
