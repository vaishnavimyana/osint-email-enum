# db/storage.py
import sqlite3
from pathlib import Path

DB_PATH = Path("data/results.db")
DB_PATH.parent.mkdir(exist_ok=True)

def init_db(db_path=str(DB_PATH)):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS emails (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT UNIQUE,
        source TEXT,
        syntax_ok INTEGER,
        mx_ok INTEGER,
        smtp_ok INTEGER,
        hunter_score REAL,
        hibp_count INTEGER,
        role TEXT,
        role_score REAL,
        source_count INTEGER,
        risk_score INTEGER,
        risk_category TEXT,
        notes TEXT,
        discovered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print(f"✅ DB initialized at {DB_PATH}")

