# Endpoint to update an existing book.
from fastapi import APIRouter, HTTPException
from models import Book, BookUpdate
import database

router = APIRouter()

@router.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, book_update: BookUpdate):
    """Update an existing book by ID."""
    db = database.get_db()
    # Checks if the book exists
    if book_id not in db:
        raise HTTPException(status_code=404, detail="Book not found")
    
    stored_book = db[book_id]
    # Only updates fields that were sent (exclude_unset=True)
    update_data = book_update.dict(exclude_unset=True)
    
    # Creates a copy of the book with updated data
    updated_book = stored_book.copy(update=update_data)
    
    # Saves the updated book back to the database
    db[book_id] = updated_book
    return updated_book