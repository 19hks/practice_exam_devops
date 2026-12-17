from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Library API")


class Book(BaseModel):
    isbn: str
    title: str
    author: str
    copies: int = Field(ge=0)


books: dict[str, Book] = {}


def find_book(isbn: str) -> Book:
    if isbn not in books:
        raise HTTPException(status_code=404, detail="Book not found")
    return books[isbn]


@app.post("/books", status_code=201)
def add_book(book: Book):
    if book.isbn in books:
        raise HTTPException(status_code=400, detail="ISBN already exists")
    books[book.isbn] = book
    return book


@app.get("/books")
def list_books():
    return list(books.values())


@app.get("/books/{isbn}")
def get_book(isbn: str):
    return find_book(isbn)


@app.patch("/books/{isbn}/borrow")
def borrow_book(isbn: str):
    book = find_book(isbn)
    if book.copies == 0:
        raise HTTPException(status_code=409, detail="No copies available")
    book.copies -= 1
    return book


@app.get("/health")
def health():
    return {"status": "ok"}