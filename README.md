# Global AI Hub - Python 202 Bootcamp Project

This project is a Library Management System developed for the Python 202 Bootcamp. The project starts as a command-line application using OOP principles, is enriched with an external API, and is finally converted into a FastAPI web service.

## Project Stages

1.  **Stage 1:** A terminal application was developed using Object-Oriented Programming (OOP) to create `Book` and `Library` classes, with data being stored persistently in a `library.json` file.
2.  **Stage 2:** The application was enhanced by integrating the Open Library Books API, allowing books (title, author) to be added automatically using only their ISBN. Error handling (`try-except`) was implemented for invalid ISBNs.
3.  **Stage 3:** The entire library logic was converted into a web service using FastAPI. Endpoints for `GET`, `POST`, and `DELETE` methods were created.

## Setup

Follow these steps to set up the project on your local machine.

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/](https://github.com/)denizardaoglu/libraryproject.git
    cd libraryproject
    ```

2.  **Install Dependencies:**
    Install the required Python libraries using the `requirements.txt` file.
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### Terminal Application (Stage 1 & 2)

To start the command-line interface, run the `main.py` file:

```bash
python main.py

```markdown
### API Server (Stage 3)

To start the FastAPI server, use the following command:

```bash
uvicorn api:app --reload
```

The server will run by default at `http://127.0.0.1:8000`.

### API Documentation and Endpoints

While the server is running, you can access the interactive API documentation (Swagger UI) in your browser:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

#### Available Endpoints

* **`GET /books`**: Lists all books in the library.
* **`POST /books`**: Adds a new book using its ISBN.
    * **Request Body:** `{"isbn": "9780441013593"}`
* **`DELETE /books/{isbn}`**: Deletes the book with the specified ISBN.
```

## Testing Strategy: A Journey Through Project Stages

This project was developed in three distinct stages, with the codebase evolving at each step. As a result, the tests for each stage are designed to work with the code as it existed at that specific point in time.

To accurately test each stage, you should check out the corresponding commit from the project's history and run the relevant test file. This allows you to see how each feature was validated as it was being built.

### How to Test Each Stage

First, find the relevant commit hashes for the end of each stage using the `git log` command:

```bash
git log --oneline

Stage 1 Test

Bash

# Checkout the Stage 1 commit (use the actual hash from your log)
git checkout <hash-for-stage-1-commit>

# Install dependencies for Stage 1
pip install -r requirements.txt

# Run the Stage 1 tests
pytest test_stage1.py

Stage 2 Test

Bash

# Return to the latest version and checkout the Stage 2 commit
git checkout main
git checkout <hash-for-stage-2-commit>

# Install dependencies for Stage 2 (this will add httpx)
pip install -r requirements.txt

# Run the Stage 2 tests
pytest test_stage2.py

Stage 3 Test

Bash

# Return to the main branch (latest version)
git checkout main

# Install all final dependencies (this will add fastapi and uvicorn)
pip install -r requirements.txt

# Run the Stage 3 tests
pytest test_stage3.py

After you finish testing a specific stage, you can always return to the latest version of the project by running git checkout main.

