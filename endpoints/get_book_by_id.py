# Endpoint to retrieve a specific book by its ID.

from fastapi import APIRouter, HTTPException
from models import Book
import database

router = APIRouter()

@router.get("/books/{book_id}", response_model=Book)
def get_book_by_id(book_id: int):
    """Retrieve a specific book by its ID."""
    db = database.get_db()

    # Checks if the book exists
    if book_id not in db:
        raise HTTPException(status_code=404, detail="Book not found")
    return db[book_id]