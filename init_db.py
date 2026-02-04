import sqlite3

db = sqlite3.connect("wildlife.db")
db.execute("""
CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    node_id TEXT,
    timestamp TEXT,
    event_type TEXT,
    soil INTEGER,
    light INTEGER,
    status TEXT
)
""")
db.commit()
db.close()

print("Database ready")
