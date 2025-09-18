# database.py
import sqlite3
from typing import List, Tuple

DB_FILE = "attendance.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS attendance (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    timestamp TEXT NOT NULL,
                    latitude REAL,
                    longitude REAL,
                    meta TEXT
                )""")
    conn.commit()
    conn.close()

def insert_attendance(name: str, timestamp: str, latitude: float=None, longitude: float=None, meta: str=None):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT INTO attendance (name, timestamp, latitude, longitude, meta) VALUES (?, ?, ?, ?, ?)",
              (name, timestamp, latitude, longitude, meta))
    conn.commit()
    conn.close()

def fetch_all(limit: int=1000) -> List[Tuple]:
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT id, name, timestamp, latitude, longitude, meta FROM attendance ORDER BY timestamp DESC LIMIT ?", (limit,))
    rows = c.fetchall()
    conn.close()
    return rows
