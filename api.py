from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from main import Library, Book as LibraryBook

app = FastAPI(
    title="Library API",
    description="Project for the Global AI Hub Python 202 Bootcamp.",
    version="1.0.0"
)

library = Library()

class BookModel(BaseModel):
    title: str
    author: str
    isbn: str

class ISBNModel(BaseModel):
    isbn: str

@app.get("/books", response_model=list[BookModel], summary="List All Books")
def get_all_books():
    return library.books

@app.post("/books", response_model=BookModel, summary="Add a Book via ISBN")
def add_book_via_api(isbn_model: ISBNModel):
    isbn = isbn_model.isbn
    book = library.add_book_by_isbn(isbn)
    if book:
        return book
    raise HTTPException(
        status_code=404, 
        detail=f"Book with ISBN {isbn} could not be found or added."
    )

@app.delete("/books/{isbn}", summary="Delete a Book")
def delete_book_by_isbn(isbn: str):
    if library.remove_book(isbn):
        return {"message": f"Book with ISBN {isbn} was successfully deleted."}
    raise HTTPException(
        status_code=404, 
        detail=f"Book to be deleted was not found: ISBN {isbn}"
    )
