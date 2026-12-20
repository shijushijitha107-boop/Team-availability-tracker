r"""Team Availability Tracker (starter). Complete every TODO, then delete the TODO comments.

Run it:
    Windows:        python -m venv .venv
                    .venv\Scripts\python -m pip install -r requirements.txt
                    .venv\Scripts\python app.py
    macOS / Linux:  python3 -m venv .venv
                    .venv/bin/python -m pip install -r requirements.txt
                    .venv/bin/python app.py
Test a failing save:  start with FAIL_PATCH=1  (see failure_testing.md)
"""
import json
import os
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, jsonify, request

HERE = Path(__file__).parent
DB_PATH = HERE / "team.db"
FAIL_PATCH = os.environ.get("FAIL_PATCH") == "1"   # makes every PATCH fail, to test the page

app = Flask(__name__)


def get_db():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with closing(get_db()) as conn, conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            available INTEGER NOT NULL DEFAULT 0 CHECK (available IN (0, 1)))""")
        if conn.execute("SELECT COUNT(*) FROM members").fetchone()[0] == 0:
            members = json.loads((HERE / "members.json").read_text(encoding="utf-8"))
            conn.executemany("INSERT INTO members (id, name, role, available) VALUES (?, ?, ?, ?)",
                             [(m["id"], m["name"], m["role"], int(m["available"])) for m in members])


def to_json(row):
    # SQLite stores true/false as 1/0: turn it back into a real boolean for JSON
    return {"id": row["id"], "name": row["name"], "role": row["role"], "available": bool(row["available"])}


@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.get("/members")
def list_members():
    # TODO: select every member ordered by name and return a JSON list made with to_json()
    return jsonify({"error": "GET /members is not written yet"}), 501


@app.patch("/members/<int:member_id>")
def update_member(member_id):
    if FAIL_PATCH:
        return jsonify({"error": "Saving failed (FAIL_PATCH=1 test mode)."}), 500
    data = request.get_json(silent=True)
    # TODO: the body must be a dict with "available" set to true or false: isinstance(value, bool).
    #       Anything else ("yes", 1, missing) gets {"error": "..."} with status 400.
    # TODO: UPDATE members SET available = ? WHERE id = ?   (store int(value)); rowcount == 0 means 404
    # TODO: return the updated member with to_json() (status 200)
    return jsonify({"error": "PATCH /members/<id> is not written yet"}), 501


init_db()

if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", "5000")))
