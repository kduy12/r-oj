from pathlib import Path
from flask import Flask
from app.auth import auth_bp, login_manager
from app.config import Config
from app.db import close_db, init_db
from app.routes.admin import admin_bp
from app.routes.main import main_bp
from app.routes.problems import problems_bp
from app.routes.submissions import submissions_bp


def create_app(test_config: dict | None = None) -> Flask:
    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.config.from_object(Config)
    if test_config:
        app.config.update(test_config)

    if not app.config.get("DATABASE_URL"):
        Path(app.config["DATA_DIR"]).mkdir(parents=True, exist_ok=True)

    init_db(
        Path(app.config["DB_PATH"]),
        database_url=app.config.get("DATABASE_URL", ""),
        admin_username=app.config["ADMIN_USERNAME"],
        admin_password=app.config["ADMIN_PASSWORD"],
    )

    login_manager.init_app(app)
    app.teardown_appcontext(close_db)

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(problems_bp)
    app.register_blueprint(submissions_bp)
    app.register_blueprint(admin_bp)

    return app
