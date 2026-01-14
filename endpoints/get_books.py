# Endpoint to retrieve all books with optional filtering and pagination.

from fastapi import APIRouter, Query
from typing import List, Optional
from models import Book
import database

router = APIRouter()

@router.get("/books", response_model=List[Book])
def get_all_books(
    skip: int = 0,
    limit: int = 10,
    author: Optional[str] = None,
    genre: Optional[str] = None,
    publication_year: Optional[int] = None
):
    """
    Retrieves all books.
    Includes filtering (by author, genre, year) and pagination (skip/limit).
    """
    # Gets the dictionary of books from the database module
    db = database.get_db()
    books_list = list(db.values())

    # Filtering logic, Applies filters only if the specific parameter is provided
    if author:
        books_list = [b for b in books_list if b.author.lower() == author.lower()]
    if genre:
        books_list = [b for b in books_list if b.genre.lower() == genre.lower()]
    if publication_year:
        books_list = [b for b in books_list if b.publication_year == publication_year]

    # Pagination logic, Return a specific slice of the list based on skip/limit
    return books_list[skip : skip + limit]