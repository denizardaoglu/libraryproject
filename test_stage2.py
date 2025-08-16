import pytest
from unittest.mock import patch
from main import Library
import os

@pytest.fixture
def library_fixture():
    lib = Library("test_library_stage2.json")
    yield lib
    if os.path.exists("test_library_stage2.json"):
        os.remove("test_library_stage2.json")

@patch('main.httpx.get')
def test_add_book_by_isbn_success(mock_get, library_fixture):
    mock_response = mock_get.return_value
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "title": "The Hobbit",
        "authors": [{"key": "/authors/OL26320A"}],
        "isbn_13": ["978-0345339683"]
    }
    
    isbn = "9780345339683"
    book = library_fixture.add_book_by_isbn(isbn)
    
    assert book is not None
    assert book.title == "The Hobbit"
    assert len(library_fixture.books) == 1

@patch('main.httpx.get')
def test_add_book_by_isbn_not_found(mock_get, library_fixture):
    import httpx
    mock_response = httpx.Response(404)
    mock_get.side_effect = httpx.HTTPStatusError(message="Not Found", request=None, response=mock_response)

    isbn = "0000000000000"
    book = library_fixture.add_book_by_isbn(isbn)

    assert book is None
    assert len(library_fixture.books) == 0
    