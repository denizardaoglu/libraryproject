import json
import os
import httpx

class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = ", ".join(author) if isinstance(author, list) else author
        self.isbn = isbn

    def __str__(self):
        return f'"{self.title}" by {self.author} (ISBN: {self.isbn})'

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn
        }
    
class Library:
    def __init__(self, filename="library.json"):
        self.filename = filename
        self.books = self.load_books()

    def load_books(self):
        if not os.path.exists(self.filename):
            return []
        try:
            with open(self.filename, 'r') as f:
                data = json.load(f)
                return [Book(**book_data) for book_data in data]
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def save_books(self):
        with open(self.filename, 'w') as f:
            json.dump([book.to_dict() for book in self.books], f, indent=4) 

    def add_book_by_isbn(self, isbn):
        url = f"https://openlibrary.org/isbn/{isbn}.json"
        try:
            response = httpx.get(url, follow_redirects=True)
            response.raise_for_status()

            data = response.json()
            title = data.get("title", "No Title Available")
            
            authors_data = data.get("authors", [])
            authors = [author.get("key").split('/')[-1] for author in authors_data]
            
            if not authors:
                authors = ["No Author Available"]

            new_book = Book(title, ", ".join(authors), isbn)
            self.books.append(new_book)
            self.save_books()
            print(f"\nSuccessfully added: {new_book}")
            return new_book

        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                print(f"\nError: Book with ISBN {isbn} not found.")
            else:
                print(f"\nError: API request failed. Status Code: {e.response.status_code}")
            return None
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}")
            return None
            
    def remove_book(self, isbn):
        initial_count = len(self.books)
        self.books = [book for book in self.books if book.isbn != isbn]
        if len(self.books) < initial_count:
            self.save_books()
            print(f"Book with ISBN {isbn} successfully deleted.")
            return True
        else:
            print(f"No book found matching ISBN {isbn}.")
            return False

    def list_books(self):
        if not self.books:
            print("The library is empty.")
            return
        print("\n--- Books in Library ---")
        for book in self.books:
            print(book)
        print("------------------------\n")

    def find_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                return book
        return None


def main():
    library = Library()

    while True:
        print("\n--- Library Management System ---")
        print("1. Add Book (by ISBN)")
        print("2. Delete Book")
        print("3. List All Books")
        print("4. Find a Book")
        print("5. Exit")

        choice = input("Your choice (1-5): ")

        if choice == '1':
            isbn = input("Enter the ISBN of the book to add: ")
            library.add_book_by_isbn(isbn)
        elif choice == '2':
            isbn = input("Enter the ISBN of the book to delete: ")
            library.remove_book(isbn)
        elif choice == '3':
            library.list_books()
        elif choice == '4':
            isbn = input("Enter the ISBN of the book to find: ")
            book = library.find_book(isbn)
            if book:
                print(f"\nBook Found: {book}")
            else:
                print("\nNo book found with this ISBN.")
        elif choice == '5':
            print("Exiting the application...")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
    
    



