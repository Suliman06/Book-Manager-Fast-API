# Endpoint to create a new book.

from fastapi import APIRouter, status
from models import Book, BookCreate
import database

router = APIRouter()

@router.post("/books", response_model=Book, status_code=status.HTTP_201_CREATED)
def create_book(book_in: BookCreate):
    """Creates a new book."""
    db = database.get_db()
    new_id = database.get_next_id()
    
    # Creates the book object with a new ID
    new_book = Book(id=new_id, **book_in.dict())
    
    # Saves the new book to the database
    db[new_id] = new_book
    return new_book