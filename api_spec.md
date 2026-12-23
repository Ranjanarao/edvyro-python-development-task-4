# Practice Bookshop API

| Method and path | Query parameters | Success | Errors |
|---|---|---|---|
| GET /health | | 200 {"status": "ok"} | |
| GET /books | category, min_price (>= 0), max_price (>= 0), in_stock (true/false), limit (1-100, default 20), offset (>= 0) | 200 {"count": n, "items": [book, ...]} | 422 bad numbers, or min_price > max_price |
| GET /books/search | q (at least 2 characters) | 200 [book, ...] (may be empty) | 422 if q is missing or too short |
| GET /books/{id} | | 200 book | 404 {"detail": "Book not found"} |

A book: `{"id": "BK001", "title": "The Silent River", "author": "O. Fernandes", "category": "Science", "price_inr": 849, "rating": 3, "in_stock": true, "pages": 390}`
(`pages` is null when unknown; `in_stock` is a JSON true/false.)

## Example requests (put these in your README with real responses)
```
curl "http://127.0.0.1:8000/books?category=Science&in_stock=true"
curl "http://127.0.0.1:8000/books?min_price=300&max_price=700&limit=5"
curl "http://127.0.0.1:8000/books/search?q=orchard"
curl "http://127.0.0.1:8000/books/BK999"
```

Prefer Flask? Keep the same paths, parameters and status codes; use flask.abort(404) and return 422 with a JSON message.
