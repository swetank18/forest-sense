from flask import Flask, request, render_template
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)
DB = "wildlife.db"

def init_db():
    db = sqlite3.connect(DB)
    db.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            node_id TEXT,
            timestamp TEXT,
            event_type TEXT,
            soil INTEGER,
            status TEXT
        )
    """)
    db.commit()
    db.close()

init_db()

@app.route("/api/event", methods=["POST"])
def add_event():
    data = request.json
    db = sqlite3.connect(DB)
    db.execute(
        "INSERT INTO events (node_id, timestamp, event_type, soil, status) VALUES (?, ?, ?, ?, ?)",
        (
            data["node_id"],
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            data["event_type"],
            data["soil"],
            data["status"]
        )
    )
    db.commit()
    db.close()
    return {"ok": True}

@app.route("/")
def dashboard():
    db = sqlite3.connect(DB)
    events = db.execute(
        "SELECT node_id, timestamp, event_type, soil, status FROM events ORDER BY id DESC"
    ).fetchall()
    db.close()
    return render_template("index.html", events=events)

app.run(debug=True)

