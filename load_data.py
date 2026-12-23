"""Create books.db from data/books.csv (run once, and again after changing the CSV)."""
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCHEMA = """
CREATE TABLE IF NOT EXISTS books (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    category TEXT NOT NULL,
    price_inr INTEGER NOT NULL CHECK (price_inr >= 0),
    rating INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5),
    in_stock INTEGER NOT NULL CHECK (in_stock IN (0, 1)),
    pages INTEGER
);
"""


def load(db_path=ROOT / "books.db", csv_path=ROOT / "data" / "books.csv"):
    conn = sqlite3.connect(db_path)
    conn.executescript("DROP TABLE IF EXISTS books;" + SCHEMA)
    with open(csv_path, newline="", encoding="utf-8") as fh:
        rows = [(r["id"], r["title"], r["author"], r["category"], int(r["price_inr"]), int(r["rating"]),
                 1 if r["in_stock"] == "true" else 0, int(r["pages"]) if r["pages"] else None) for r in csv.DictReader(fh)]
    conn.executemany("INSERT INTO books VALUES (?, ?, ?, ?, ?, ?, ?, ?)", rows)
    conn.commit()
    conn.close()
    print(f"loaded {len(rows)} books into {db_path}")


if __name__ == "__main__":
    load()
