from enum import Enum

from pydantic import BaseModel


class SortField(str, Enum):
    """the only fields you can sort by"""
    title = "title"
    author = "author"
    rating = "rating"
    year = "year"


class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    author_id: int
    genre: str
    rating: float
    year: int
    available: bool
