import sqlite3
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).parent / "psy_req.db"

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS help_requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL UNIQUE,
    age INTEGER NOT NULL,
    fullname TEXT NOT NULL,
    q1 TEXT,
    q2 TEXT,
    q3 TEXT,
    q4 TEXT,
    q5 TEXT,
    status TEXT NOT NULL DEFAULT 'in progress',
    created_at TEXT NOT NULL
)
"""

def init_db() -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
        conn.execute(CREATE_TABLE_SQL)
        conn.commit()
    finally:
        conn.close()

def get_user(user_id: int):
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM help_requests WHERE user_id = ?", (user_id,))
        user = cursor.fetchone()
        return user
    finally:
        conn.close()

def update_status(user_id: int, status: str) -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE help_requests SET status = ? WHERE user_id = ?", (status, user_id))
        conn.commit()
    finally:
        conn.close()

def get_status(user_id: int) -> str | None:
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT status FROM help_requests WHERE user_id = ?", (user_id,))
        result = cursor.fetchone()
        return result[0] if result else None
    finally:
        conn.close()

def save_psy_request(user_id: int, age: int, fullname: str, q1: str, q2: str, q3: str, q4: str, q5: str) -> int:
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO help_requests (user_id, age, fullname, q1, q2, q3, q4, q5, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (user_id, age, fullname, q1, q2, q3, q4, q5, datetime.utcnow().isoformat())
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()