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

    def add_book(self, book):
        self.books.append(book)
        self.save_books()
        print(f"Successfully added: {book}")
            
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
        print("1. Add Book")
        print("2. Delete Book")
        print("3. List All Books")
        print("4. Find a Book")
        print("5. Exit")

        choice = input("Your choice (1-5): ")

        if choice == '1':
            title = input("Enter book title: ")
            author = input("Enter author name: ")
            isbn = input("Enter ISBN: ")
            new_book = Book(title, author, isbn)
            library.add_book(new_book)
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



