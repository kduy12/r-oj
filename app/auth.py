from functools import wraps
from flask import Blueprint, abort, current_app, flash, redirect, render_template, request, url_for
from flask_login import LoginManager, UserMixin, current_user, login_required, login_user, logout_user
from werkzeug.security import check_password_hash, generate_password_hash
from app.db import get_db

login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message = "Vui lòng đăng nhập để tiếp tục."
login_manager.login_message_category = "info"

auth_bp = Blueprint("auth", __name__)


class User(UserMixin):
    def __init__(self, row):
        self.id = row["id"]
        self.username = row["username"]
        self.role = row["role"]
        self.created_at = row["created_at"]

    @property
    def is_admin(self) -> bool:
        return self.role == "admin"


@login_manager.user_loader
def load_user(user_id: str):
    db = get_db()
    row = db.execute("SELECT id, username, role, created_at FROM users WHERE id = ?", (user_id,)).fetchone()
    return User(row) if row else None


def admin_required(fn):
    @wraps(fn)
    @login_required
    def wrapper(*args, **kwargs):
        if not current_user.is_admin:
            abort(403)
        return fn(*args, **kwargs)

    return wrapper


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        db = get_db()
        row = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if row and check_password_hash(row["password_hash"], password):
            login_user(User(row), remember=bool(request.form.get("remember")))
            next_url = request.args.get("next")
            if next_url and next_url.startswith("/"):
                return redirect(next_url)
            return redirect(url_for("main.dashboard"))
        flash("Tên đăng nhập hoặc mật khẩu không đúng.", "error")

    return render_template("login.html", invite_enabled=bool(current_app.config.get("INVITE_CODE")))


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    invite_code = current_app.config.get("INVITE_CODE", "")
    if not invite_code:
        flash("Tính năng tự đăng ký đang tắt. Liên hệ quản trị viên để được cấp tài khoản.", "info")
        return redirect(url_for("auth.login"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        code = request.form.get("invite_code", "").strip()

        if code != invite_code:
            flash("Mã mời không hợp lệ.", "error")
        elif len(username) < 3 or len(username) > 32 or not username.replace("_", "").replace("-", "").isalnum():
            flash("Username phải dài 3–32 ký tự (chữ cái, số, `_`, `-`).", "error")
        elif len(password) < 6:
            flash("Mật khẩu phải có ít nhất 6 ký tự.", "error")
        else:
            db = get_db()
            existing = db.execute("SELECT id FROM users WHERE username = ?", (username,)).fetchone()
            if existing:
                flash("Username này đã tồn tại.", "error")
            else:
                db.execute(
                    "INSERT INTO users (username, password_hash, role) VALUES (?, ?, 'learner')",
                    (username, generate_password_hash(password)),
                )
                db.commit()
                flash("Đăng ký thành công! Bạn có thể đăng nhập ngay.", "success")
                return redirect(url_for("auth.login"))

    return render_template("register.html")


@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("Đã đăng xuất.", "info")
    return redirect(url_for("auth.login"))
