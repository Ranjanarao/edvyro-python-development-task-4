"""pytest -q   (uses a fresh database built from data/books.csv)"""
import pytest
from fastapi.testclient import TestClient

import load_data
from app import db
from app.main import app


@pytest.fixture(autouse=True)
def fresh_db(tmp_path, monkeypatch):
    path = tmp_path / "test.db"
    load_data.load(db_path=path)
    monkeypatch.setattr(db, "DB_PATH", path)
    monkeypatch.setattr("app.main.connect", lambda: db.connect(path))


client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_list_all_books():
    body = client.get("/books", params={"limit": 100}).json()
    assert body["count"] == 30 and len(body["items"]) == 30


def test_get_one_book():
    r = client.get("/books/BK001")
    assert r.status_code == 200 and r.json()["title"] == "The Silent River"


def test_unknown_book_is_404():
    assert client.get("/books/BK999").status_code == 404


def test_negative_price_is_422():
    assert client.get("/books", params={"min_price": -1}).status_code == 422


def test_min_above_max_is_422():
    assert client.get("/books", params={"min_price": 900, "max_price": 100}).status_code == 422


def test_search_is_case_insensitive():
    items = client.get("/books/search", params={"q": "orchard"}).json()
    assert items and all("orchard" in (b["title"] + b["category"]).lower() for b in items)


def test_in_stock_filter():
    body = client.get("/books", params={"in_stock": True, "limit": 100}).json()
    assert body["count"] == 19 and all(b["in_stock"] for b in body["items"])
