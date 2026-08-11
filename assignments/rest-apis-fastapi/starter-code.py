# Starter Code: Building REST APIs with FastAPI

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()


class Book(BaseModel):
    id: int
    title: str
    author: str


# In-memory storage for this assignment
books = []


@app.get("/books")
def list_books():
    # Task 1: Return all books as JSON
    pass


@app.post("/books", status_code=status.HTTP_201_CREATED)
def create_book(book: Book):
    # Task 1: Add a new book and return it
    pass


@app.get("/books/{book_id}")
def get_book(book_id: int):
    # Task 2: Return one book by ID or raise 404
    pass


@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    # Task 2: Delete one book by ID or raise 404
    # Example response: {"message": "Book deleted"}
    pass


# Task 3 ideas:
# - Validate duplicate IDs before insertion
# - Improve response messages and error details
# - Add status codes where appropriate
