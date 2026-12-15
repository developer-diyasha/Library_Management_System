"""Saves and reads the library books and members (SQLite database)."""
import sqlite3

DB_NAME = "library.db"


def connect():
    """Open the database and make sure the tables exist."""
    connection = sqlite3.connect(DB_NAME)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS books (
            book_id   TEXT PRIMARY KEY,
            title     TEXT NOT NULL,
            author    TEXT NOT NULL,
            issued_to TEXT NOT NULL DEFAULT '',
            due_date  TEXT NOT NULL DEFAULT ''
        )
    """)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS members (
            member_id TEXT PRIMARY KEY,
            name      TEXT NOT NULL,
            phone     TEXT NOT NULL
        )
    """)
    return connection


def load_books():
    """Return all books as a dictionary: {book_id: {...}}."""
    connection = connect()
    try:
        rows = connection.execute(
            "SELECT book_id, title, author, issued_to, due_date FROM books ORDER BY book_id"
        ).fetchall()
    finally:
        connection.close()
    return {book_id: {"title": title, "author": author,
                      "issued_to": issued_to, "due_date": due_date}
            for book_id, title, author, issued_to, due_date in rows}


def save_books(books):
    """Replace all saved books with the given dictionary."""
    connection = connect()
    try:
        with connection:
            connection.execute("DELETE FROM books")
            connection.executemany(
                "INSERT INTO books VALUES (?, ?, ?, ?, ?)",
                [(book_id, b["title"], b["author"], b["issued_to"], b.get("due_date", ""))
                 for book_id, b in books.items()])
    finally:
        connection.close()


def load_members():
    """Return all members as a dictionary: {member_id: {...}}."""
    connection = connect()
    try:
        rows = connection.execute(
            "SELECT member_id, name, phone FROM members ORDER BY member_id").fetchall()
    finally:
        connection.close()
    return {member_id: {"name": name, "phone": phone} for member_id, name, phone in rows}


def save_members(members):
    """Replace all saved members with the given dictionary."""
    connection = connect()
    try:
        with connection:
            connection.execute("DELETE FROM members")
            connection.executemany(
                "INSERT INTO members VALUES (?, ?, ?)",
                [(member_id, m["name"], m["phone"]) for member_id, m in members.items()])
    finally:
        connection.close()