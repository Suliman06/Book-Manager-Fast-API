# I decided to centralize the Pydantic models in this file to ensure consistency.
# Any changes here would automatically update all endpoints, this is for easier improving in teh future.

from pydantic import BaseModel, Field, validator
from typing import Optional

class BookBase(BaseModel):
    # Shared fields with validation constraints
    title: str = Field(..., max_length=200, description="Title of the book")
    author: str = Field(..., max_length=100, description="Author of the book")
    isbn: Optional[str] = Field(None, min_length=13, max_length=13, description="13-digit ISBN")
    publication_year: Optional[int] = Field(None, ge=1000, le=2024, description="Year between 1000-2024")
    genre: Optional[str] = Field(None, max_length=50, description="Genre of the book")

    # Custom validator to ensure ISBN contains only digits
    @validator('isbn')
    def validate_isbn_numeric(cls, v):
        if v is not None and not v.isdigit():
            raise ValueError('ISBN must contain only digits')
        return v

class BookCreate(BookBase):
    """Schema for creating a book (inherits all rules from BookBase)."""
    pass

class BookUpdate(BaseModel):
    """Schema for updating a book. All fields are optional to allow partial updates."""
    title: Optional[str] = Field(None, max_length=200)
    author: Optional[str] = Field(None, max_length=100)
    isbn: Optional[str] = Field(None, min_length=13, max_length=13)
    publication_year: Optional[int] = Field(None, ge=1000, le=2024)
    genre: Optional[str] = Field(None, max_length=50)

class Book(BookBase):
    """Schema for reading a book response (includes the database ID)."""
    id: int

    class Config:
        from_attributes = True