# I decided to use a modular structure for the FastAPI application.
# Each endpoint is in its own file within the 'endpoints' folder for better 
# organization and easier maintainability.

import uvicorn
from fastapi import FastAPI

# Import the routers from the 'endpoints' package
from endpoints import (
    get_books,
    get_book_by_id,
    create_book,
    update_book,
    delete_book
)

# Initialize the App
app = FastAPI(
    title="Book Management API",
    description="A CRUD API for books using a modular file structure.",
    version="1.0.0"
)

# Connect all the separate endpoint files to the main app
app.include_router(get_books.router)
app.include_router(get_book_by_id.router)
app.include_router(create_book.router)
app.include_router(update_book.router)
app.include_router(delete_book.router)

# Run the server
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)