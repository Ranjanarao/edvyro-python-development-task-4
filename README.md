# Practice Bookshop REST API

A Python REST API Capstone Project developed using FastAPI and SQLite.

## Technologies Used
- Python
- FastAPI
- SQLite
- Pytest

## Features
- List all books
- Get book details by ID
- Search books by title or category
- Filter books by price, category and stock
- Input validation and error handling
- Automated API testing

## Installation

Install dependencies:

pip install -r requirements.txt

Load book data:

python load_data.py

Run the API:

uvicorn app.main:app --reload

Open API documentation:

http://127.0.0.1:8000/docs

## Testing

Run:

pytest -q

## Project Status
All 8 automated tests passed.
