# Endpoint to delete a book by ID.

from fastapi import APIRouter, HTTPException
import database

router = APIRouter()

@router.delete("/books/{book_id}")
def delete_book(book_id: int):
    if book_id not in database.books_db:
        raise HTTPException(status_code=404, detail="Book not found")
    
    # Deletes the book from the database
    del database.books_db[book_id]
    return {"detail": "Book deleted successfully"}