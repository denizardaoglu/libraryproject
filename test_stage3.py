import pytest
from fastapi.testclient import TestClient
from api import app

client = TestClient(app)

def test_get_all_books():
    response = client.get("/books")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_add_book_success():
    response = client.post("/books", json={"isbn": "9780441013593"})
    assert response.status_code == 200
    data = response.json()
    assert data["isbn"] == "9780441013593"
    assert "Dune" in data["title"]

def test_add_book_not_found():
    response = client.post("/books", json={"isbn": "0000000000000"})
    assert response.status_code == 404

def test_delete_book():
    client.post("/books", json={"isbn": "978-0132350884"})
    
    response = client.delete("/books/978-0132350884")
    assert response.status_code == 200
    assert response.json() == {"message": "Book with ISBN 978-0132350884 was successfully deleted."}

def test_delete_book_not_found():
    response = client.delete("/books/1111111111111")
    assert response.status_code == 404
    
    