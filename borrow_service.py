"""Borrowing rules: loan period, book limit per member and late fines."""
from datetime import date, timedelta

from database import save_books

LOAN_DAYS = 14      # days a member can keep a book
MAX_BOOKS = 3       # books one member can hold at a time
FINE_PER_DAY = 2    # fine (in rupees) for each late day


def count_member_books(books, member_id):
    return sum(1 for book in books.values() if book["issued_to"] == member_id)


def issue_book(books, members, book_id, member_id, today=None):
    """Issue a book to a member. Return a message saying what happened."""
    today = today or date.today()
    if book_id not in books:
        return "Book not found."
    if books[book_id]["issued_to"]:
        return "This book is already issued."
    if member_id not in members:
        return "Member not found. Add the member first."
    if count_member_books(books, member_id) >= MAX_BOOKS:
        return f"This member already has {MAX_BOOKS} books. Return one first."
    due = today + timedelta(days=LOAN_DAYS)
    books[book_id]["issued_to"] = member_id
    books[book_id]["due_date"] = due.isoformat()
    save_books(books)
    return f"Book issued. Due date: {due}."


def calculate_fine(due_date, today):
    """Return the fine for a book due on due_date (0 if it is not late)."""
    late_days = (today - date.fromisoformat(due_date)).days
    return max(late_days, 0) * FINE_PER_DAY


def return_book(books, book_id, today=None):
    """Return a book. Tell the member the fine if the book is late."""
    today = today or date.today()
    if book_id not in books:
        return "Book not found."
    book = books[book_id]
    if not book["issued_to"]:
        return "This book was not issued."
    fine = calculate_fine(book["due_date"], today) if book.get("due_date") else 0
    book["issued_to"] = ""
    book["due_date"] = ""
    save_books(books)
    if fine:
        return f"Book returned. Late fine: Rs {fine}."
    return "Book returned."


def overdue_books(books, today=None):
    """Return a list of (book_id, book, fine) for all late books."""
    today = today or date.today()
    late = []
    for book_id, book in books.items():
        if book["issued_to"] and book.get("due_date"):
            fine = calculate_fine(book["due_date"], today)
            if fine:
                late.append((book_id, book, fine))
    return late