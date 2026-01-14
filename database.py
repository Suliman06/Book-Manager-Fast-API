# Shared module to handle the in-memory database operations.

# In-memory storage for books
books_db = {}
id_counter = 1

def get_db():
    """Returns the database dictionary."""
    return books_db

def get_next_id():
    """Auto-increments and returns a unique ID."""
    global id_counter
    current_id = id_counter
    id_counter += 1
    return current_id