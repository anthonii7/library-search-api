# Library Search API

Module 5 exercise: path parameters and query parameters in FastAPI.

```
library-search-api/
├── app/
│   ├── main.py              ← creates the app, includes the router
│   ├── routers/
│   │   └── books.py         ← sample data + the 3 endpoints
│   └── schemas/
│       └── book.py          ← BookResponse and the SortField enum
└── requirements.txt
```

## Run it

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs.

## Endpoints

| Method | Path | Does |
|---|---|---|
| GET | `/books/{book_id}` | One book, or 404 |
| GET | `/books` | Search with `genre`, `min_rating` (0-5), `sort_by` (title / author / rating / year), `limit` (1-100) |
| GET | `/books/authors/{author_id}/books` | All books by one author, or 404 if the author doesn't exist |

## Things to try

| URL | Result |
|---|---|
| `/books?genre=sci-fi&sort_by=year` | Sci-fi books, oldest first (genre isn't case sensitive) |
| `/books?min_rating=4.5&limit=3` | Top-rated books, max 3 |
| `/books/authors/2/books` | Tolkien's books |
| `/books?sort_by=pages` | 422, not a SortField option |
| `/books?min_rating=7` | 422, rating has to be 0-5 |
| `/books/authors/99/books` | 404, no author 99 |
