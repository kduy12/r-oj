import os
from app import create_app

app = create_app()

if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    debug = os.getenv("FLASK_DEBUG", "0") == "1"
    db_mode = "PostgreSQL" if app.config.get("DATABASE_URL") else f"SQLite ({app.config['DB_PATH']})"
    print(f"R-OJ (webR edition) đang chạy tại http://127.0.0.1:{port} | DB: {db_mode}")
    app.run(host="0.0.0.0", port=port, debug=debug)
