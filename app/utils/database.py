import sqlite3
from contextlib import contextmanager
from pathlib import Path
import config


# Ensure DB and table exist
def init_db():
    Path(config.DB_PATH).touch(exist_ok=True)
    with sqlite3.connect(config.DB_PATH) as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            original_url TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            visit_count INTEGER DEFAULT 0
        )
        """)
        conn.commit()


@contextmanager
def get_db():
    conn = sqlite3.connect(config.DB_PATH)
    try:
        yield conn
    finally:
        conn.close()
