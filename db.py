import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parents[1] / "books.db"


def connect(path=DB_PATH):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row  # rows behave like dicts: dict(row)
    return conn
