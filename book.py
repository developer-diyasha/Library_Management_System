"""Book actions: take input, call the rules, show the result."""
import book_service
import borrow_service


def ask(message):
    while True:
        value = input(message).strip()
        if value:
            return value
        print("This cannot be empty.")


def show(book_id, book):
    status = "Available"
    if book["issued_to"]:
        status = f"Issued to member {book['issued_to']}"
        if book.get("due_date"):
            status += f" (due {book['due_date']})"
    print(f"ID: {book_id} | {book['title']} by {book['author']} | {status}")


def add_book(books):
    book_id = ask("Book ID: ")
    title = ask("Title: ")
    author = ask("Author: ")
    print(book_service.add_book(books, book_id, title, author))


def view_books(books):
    if not books:
        print("No books found.")
    for book_id, book in books.items():
        show(book_id, book)


def search_books(books):
    results = book_service.search_books(books, ask("Title or author: "))
    if not results:
        print("No matching books.")
    for book_id, book in results:
        show(book_id, book)


def issue_book(books, members):
    book_id = ask("Book ID: ")
    member_id = ask("Member ID: ")
    print(borrow_service.issue_book(books, members, book_id, member_id))


def return_book(books):
    print(borrow_service.return_book(books, ask("Book ID: ")))


def delete_book(books):
    print(book_service.delete_book(books, ask("Book ID: ")))


def show_overdue(books):
    late = borrow_service.overdue_books(books)
    if not late:
        print("No overdue books.")
    for book_id, book, fine in late:
        print(f"ID: {book_id} | {book['title']} | Member {book['issued_to']} | "
              f"Due {book['due_date']} | Fine: Rs {fine}")