import os
import pytest
from main import Book, Library

@pytest.fixture
def library_fixture():
    lib = Library("test_library.json")
    yield lib
    if os.path.exists("test_library.json"):
        os.remove("test_library.json")

def test_add_book(library_fixture):
    book = Book("Test Title", "Test Author", "1234567890")
    library_fixture.add_book(book)
    assert len(library_fixture.books) == 1
    assert library_fixture.books[0].isbn == "1234567890"

def test_remove_book(library_fixture):
    book = Book("Test Title", "Test Author", "1234567890")
    library_fixture.add_book(book)
    assert library_fixture.remove_book("1234567890") is True
    assert len(library_fixture.books) == 0
    assert library_fixture.remove_book("0987654321") is False

def test_find_book(library_fixture):
    book = Book("Ulysses", "James Joyce", "978-0199535675")
    library_fixture.add_book(book)
    found_book = library_fixture.find_book("978-0199535675")
    assert found_book is not None
    assert found_book.title == "Ulysses"
    assert library_fixture.find_book("000-0000000000") is None

def test_persistence(library_fixture):
    book = Book("1984", "George Orwell", "978-0451524935")
    library_fixture.add_book(book)
    
    new_library = Library("test_library.json")
    assert len(new_library.books) == 1
    assert new_library.books[0].title == "1984"
