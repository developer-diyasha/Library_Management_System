"""Rules of the library: checks the data before it is saved."""
from database import save_books


def add_book(books, book_id, title, author):
    """Add a book. Return a message saying what happened."""
    if book_id in books:
        return "This ID already exists."
    books[book_id] = {"title": title, "author": author, "issued_to": "", "due_date": ""}
    save_books(books)
    return "Book added."


def search_books(books, word):
    """Return a list of (book_id, book) whose title or author has the word."""
    word = word.lower()
    return [(book_id, book) for book_id, book in books.items()
            if word in book["title"].lower() or word in book["author"].lower()]


def delete_book(books, book_id):
    if book_id not in books:
        return "Book not found."
    if books[book_id]["issued_to"]:
        return "Return the book before deleting it."
    del books[book_id]
    save_books(books)
    return "Book deleted."