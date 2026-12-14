from typing import Optional

from fastapi import APIRouter, HTTPException, Path, Query

from app.schemas.book import BookResponse, SortField

router = APIRouter(prefix="/books", tags=["books"])

# small author directory (id -> name)
authors_db = {
    1: "George Orwell",
    2: "J.R.R. Tolkien",
    3: "Frank Herbert",
    4: "Jane Austen",
    5: "Agatha Christie",
    6: "Octavia E. Butler",
}

books_db = [
    {"id": 1, "title": "1984", "author_id": 1, "genre": "Dystopian", "rating": 4.7, "year": 1949, "available": True},
    {"id": 2, "title": "Animal Farm", "author_id": 1, "genre": "Dystopian", "rating": 4.4, "year": 1945, "available": False},
    {"id": 3, "title": "The Hobbit", "author_id": 2, "genre": "Fantasy", "rating": 4.8, "year": 1937, "available": True},
    {"id": 4, "title": "The Fellowship of the Ring", "author_id": 2, "genre": "Fantasy", "rating": 4.9, "year": 1954, "available": True},
    {"id": 5, "title": "Dune", "author_id": 3, "genre": "Sci-Fi", "rating": 4.6, "year": 1965, "available": True},
    {"id": 6, "title": "Dune Messiah", "author_id": 3, "genre": "Sci-Fi", "rating": 4.1, "year": 1969, "available": False},
    {"id": 7, "title": "Pride and Prejudice", "author_id": 4, "genre": "Romance", "rating": 4.5, "year": 1813, "available": True},
    {"id": 8, "title": "Emma", "author_id": 4, "genre": "Romance", "rating": 3.9, "year": 1815, "available": True},
    {"id": 9, "title": "Murder on the Orient Express", "author_id": 5, "genre": "Mystery", "rating": 4.3, "year": 1934, "available": True},
    {"id": 10, "title": "And Then There Were None", "author_id": 5, "genre": "Mystery", "rating": 4.6, "year": 1939, "available": False},
    {"id": 11, "title": "Kindred", "author_id": 6, "genre": "Sci-Fi", "rating": 4.4, "year": 1979, "available": True},
]

# add the author's name to each book from the directory
for book in books_db:
    book["author"] = authors_db[book["author_id"]]


@router.get("", response_model=list[BookResponse])
def search_books(
    genre: Optional[str] = Query(default=None, description="Genre, not case sensitive"),
    min_rating: float = Query(default=0.0, ge=0.0, le=5.0, description="Lowest rating to show"),
    sort_by: Optional[SortField] = None,
    limit: int = Query(default=10, ge=1, le=100, description="Max books to return"),
):
    results = books_db

    if genre:
        results = [b for b in results if b["genre"].lower() == genre.lower()]
    results = [b for b in results if b["rating"] >= min_rating]

    if sort_by:
        results = sorted(results, key=lambda b: b[sort_by.value])

    return results[:limit]


@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int = Path(gt=0, description="The ID of the book")):
    for book in books_db:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail=f"Book {book_id} not found")


@router.get("/authors/{author_id}/books", response_model=list[BookResponse])
def books_by_author(author_id: int = Path(gt=0, description="The ID of the author")):
    if author_id not in authors_db:
        raise HTTPException(status_code=404, detail=f"Author {author_id} not found")
    return [b for b in books_db if b["author_id"] == author_id]
