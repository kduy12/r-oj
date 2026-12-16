from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user
from werkzeug.security import generate_password_hash
from app.auth import admin_required
from app.db import get_db

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/")
@admin_required
def index():
    db = get_db()
    users = db.execute(
        """
        SELECT u.id, u.username, u.role, u.created_at,
               (SELECT COUNT(DISTINCT problem_id) FROM submissions s WHERE s.user_id = u.id AND s.verdict = 'AC') AS solved_count,
               (SELECT COUNT(*) FROM submissions s WHERE s.user_id = u.id) AS sub_count
        FROM users u
        ORDER BY u.id ASC
        """
    ).fetchall()
    problem_count = db.execute("SELECT COUNT(*) AS cnt FROM problems WHERE status = 'published'").fetchone()["cnt"]
    return render_template("admin.html", users=users, problem_count=problem_count)


@admin_bp.route("/users/create", methods=["POST"])
@admin_required
def create_user():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    role = request.form.get("role", "learner")
    if role not in ("admin", "learner"):
        role = "learner"

    if len(username) < 3 or len(password) < 6:
        flash("Username tối thiểu 3 ký tự, mật khẩu tối thiểu 6 ký tự.", "error")
        return redirect(url_for("admin.index"))

    db = get_db()
    exists = db.execute("SELECT id FROM users WHERE username = ?", (username,)).fetchone()
    if exists:
        flash(f"Username '{username}' đã tồn tại.", "error")
        return redirect(url_for("admin.index"))

    db.execute(
        "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
        (username, generate_password_hash(password), role),
    )
    db.commit()
    flash(f"Đã tạo tài khoản '{username}' ({role}).", "success")
    return redirect(url_for("admin.index"))


@admin_bp.route("/users/<int:user_id>/delete", methods=["POST"])
@admin_required
def delete_user(user_id: int):
    if user_id == current_user.id:
        flash("Không thể tự xóa tài khoản đang đăng nhập.", "error")
        return redirect(url_for("admin.index"))
    db = get_db()
    db.execute("DELETE FROM users WHERE id = ?", (user_id,))
    db.commit()
    flash("Đã xóa người dùng.", "info")
    return redirect(url_for("admin.index"))
