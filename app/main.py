"""Practice Bookshop API (Python Task 4) with FastAPI."""

from fastapi import FastAPI, HTTPException, Query
from app.db import connect

app = FastAPI(title="Practice Bookshop API", version="1.0")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/books")
def list_books(
    category: str | None = None,
    min_price: int | None = Query(None, ge=0),
    max_price: int | None = Query(None, ge=0),
    in_stock: bool | None = None,
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
):
    if min_price is not None and max_price is not None and min_price > max_price:
        raise HTTPException(
            status_code=422,
            detail="min_price must not be greater than max_price"
        )

    conditions = []
    params = []

    if category:
        conditions.append("LOWER(category) = LOWER(?)")
        params.append(category)

    if min_price is not None:
        conditions.append("price_inr >= ?")
        params.append(min_price)

    if max_price is not None:
        conditions.append("price_inr <= ?")
        params.append(max_price)

    if in_stock is not None:
        conditions.append("in_stock = ?")
        params.append(int(in_stock))

    where = " WHERE " + " AND ".join(conditions) if conditions else ""

    with connect() as conn:
        count = conn.execute(
            "SELECT COUNT(*) FROM books" + where, params
        ).fetchone()[0]

        rows = conn.execute(
            "SELECT * FROM books" + where + " ORDER BY id LIMIT ? OFFSET ?",
            params + [limit, offset]
        ).fetchall()

    return {
        "count": count,
        "items": [dict(row) for row in rows]
    }


@app.get("/books/search")
def search_books(q: str = Query(..., min_length=2)):
    with connect() as conn:
        rows = conn.execute(
            """SELECT * FROM books
               WHERE LOWER(title) LIKE LOWER(?)
               OR LOWER(category) LIKE LOWER(?)
               ORDER BY id""",
            [f"%{q}%", f"%{q}%"]
        ).fetchall()

    return [dict(row) for row in rows]


@app.get("/books/{book_id}")
def get_book(book_id: str):
    with connect() as conn:
        row = conn.execute(
            "SELECT * FROM books WHERE id = ?", (book_id,)
        ).fetchone()

    if row is None:
        raise HTTPException(status_code=404, detail="Book not found")

    return dict(row)
