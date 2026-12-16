from app import create_app
from app.db import _qmark_to_percent_s, connect_db
from seed.seed_db import seed_database


def test_qmark_placeholder_translation():
    assert _qmark_to_percent_s("SELECT * FROM u WHERE a = ? AND b = '?'") == "SELECT * FROM u WHERE a = %s AND b = '?'"
    assert _qmark_to_percent_s("SELECT * FROM p WHERE title LIKE '%R%' AND id = ?") == "SELECT * FROM p WHERE title LIKE '%R%' AND id = %s"


def test_full_web_flow_and_webr_apis(tmp_path):
    db_path = tmp_path / "data" / "test.db"
    app = create_app(
        {
            "TESTING": True,
            "DATABASE_URL": "",
            "DATA_DIR": tmp_path / "data",
            "DB_PATH": db_path,
            "ADMIN_USERNAME": "admin",
            "ADMIN_PASSWORD": "password123",
            "INVITE_CODE": "TEST-INVITE",
        }
    )

    count = seed_database(db_path=db_path, database_url="")
    assert count == 300

    client = app.test_client()

    # Unauthenticated redirects to /login
    resp = client.get("/")
    assert resp.status_code == 302
    assert "/login" in resp.headers["Location"]

    # Register & login as learner
    resp = client.post(
        "/register",
        data={"username": "hocvien1", "password": "secret123", "invite_code": "TEST-INVITE"},
        follow_redirects=True,
    )
    assert resp.status_code == 200

    resp = client.post("/login", data={"username": "hocvien1", "password": "secret123"}, follow_redirects=True)
    assert resp.status_code == 200
    assert "0 / 300" in resp.get_data(as_text=True)

    # Grab slugs for R001, R041 (CSV dataset), R198 (ggplot2), R287 (ML with hidden labels)
    conn = connect_db(db_path)
    slugs = {
        r["code"]: r["slug"]
        for r in conn.execute("SELECT code, slug FROM problems WHERE code IN ('R001','R041','R198','R287')").fetchall()
    }
    conn.close()

    # Check bundle API returns datasets & required packages
    b_ml = client.get(f"/api/problems/{slugs['R287']}/bundle")
    assert b_ml.status_code == 200
    b_data = b_ml.get_json()
    assert b_data["grader_type"] == "ml_metrics"
    paths = [f["path"] for f in b_data["dataset_files"]]
    assert "data/train.csv" in paths
    assert "hidden/test_labels.csv" in paths
    assert "dplyr" in b_data["required_packages"]

    b_gg = client.get(f"/api/problems/{slugs['R198']}/bundle").get_json()
    assert "ggplot2" in b_gg["required_packages"]

    # Static webR R scripts served cleanly
    assert client.get("/static/r/graders.R").status_code == 200
    assert client.get("/static/r/webr_harness.R").status_code == 200
    assert client.get("/static/js/webr-runner.js").status_code == 200

    # Save WA then AC submission from client-side webR
    r_wa = client.post(
        f"/api/problems/{slugs['R001']}/submissions",
        json={"code": 'cat("sai")', "verdict": "WA", "message": "Sai output", "runtime_ms": 120},
    )
    assert r_wa.status_code == 200
    assert r_wa.get_json()["reference_solution"] == ""

    r_ac = client.post(
        f"/api/problems/{slugs['R001']}/submissions",
        json={"code": 'cat("Hoc lap trinh R\\n1027\\n")', "verdict": "AC", "message": "Khớp!", "runtime_ms": 95},
    )
    assert r_ac.status_code == 200
    ac_data = r_ac.get_json()
    assert ac_data["verdict"] == "AC"
    assert ac_data["submission_id"] is not None
    assert "cat(" in ac_data["reference_solution"]

    # Dashboard updates progress to 1 / 300
    dash = client.get("/")
    assert "1 / 300" in dash.get_data(as_text=True)

    # Submission detail & learner access control
    assert client.get(f"/submissions/{ac_data['submission_id']}").status_code == 200
    assert client.get("/admin/").status_code == 403
