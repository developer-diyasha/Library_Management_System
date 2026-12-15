"""Tests for the Library Management System. Run: python -m unittest -v"""
import os
import tempfile
import unittest
from datetime import date, timedelta

import book_service
import borrow_service
import database

TODAY = date(2026, 1, 1)


class TestLibrary(unittest.TestCase):
    def setUp(self):
        # Use a temporary database so your real library is not touched
        self.folder = tempfile.TemporaryDirectory()
        self.old_name = database.DB_NAME
        database.DB_NAME = os.path.join(self.folder.name, "test.db")
        self.books = {}
        self.members = {"M1": {"name": "Asha", "phone": "12345"}}
        for book_id in ["1", "2", "3", "4"]:
            book_service.add_book(self.books, book_id, "Title " + book_id, "Kalam")

    def tearDown(self):
        database.DB_NAME = self.old_name
        self.folder.cleanup()

    def test_add_book(self):
        self.assertEqual(self.books["1"]["title"], "Title 1")
        self.assertEqual(database.load_books()["1"]["author"], "Kalam")

    def test_duplicate_book_id(self):
        message = book_service.add_book(self.books, "1", "Other", "Someone")
        self.assertEqual(message, "This ID already exists.")

    def test_search_books(self):
        self.assertEqual(len(book_service.search_books(self.books, "KALAM")), 4)
        self.assertEqual(len(book_service.search_books(self.books, "title 2")), 1)
        self.assertEqual(book_service.search_books(self.books, "zzz"), [])

    def test_issue_book(self):
        message = borrow_service.issue_book(self.books, self.members, "1", "M1", TODAY)
        self.assertEqual(message, "Book issued. Due date: 2026-01-15.")
        self.assertEqual(self.books["1"]["issued_to"], "M1")

    def test_cannot_issue_twice(self):
        borrow_service.issue_book(self.books, self.members, "1", "M1", TODAY)
        message = borrow_service.issue_book(self.books, self.members, "1", "M1", TODAY)
        self.assertEqual(message, "This book is already issued.")

    def test_unknown_member_or_book(self):
        self.assertEqual(
            borrow_service.issue_book(self.books, self.members, "1", "X", TODAY),
            "Member not found. Add the member first.")
        self.assertEqual(
            borrow_service.issue_book(self.books, self.members, "9", "M1", TODAY),
            "Book not found.")

    def test_member_book_limit(self):
        for book_id in ["1", "2", "3"]:
            borrow_service.issue_book(self.books, self.members, book_id, "M1", TODAY)
        message = borrow_service.issue_book(self.books, self.members, "4", "M1", TODAY)
        self.assertIn("already has 3 books", message)

    def test_return_on_time_has_no_fine(self):
        borrow_service.issue_book(self.books, self.members, "1", "M1", TODAY)
        on_due_day = TODAY + timedelta(days=14)
        self.assertEqual(borrow_service.return_book(self.books, "1", on_due_day),
                         "Book returned.")
        self.assertEqual(self.books["1"]["issued_to"], "")

    def test_late_return_has_fine(self):
        borrow_service.issue_book(self.books, self.members, "1", "M1", TODAY)
        late = TODAY + timedelta(days=17)  # 3 days late, Rs 2 per day
        self.assertEqual(borrow_service.return_book(self.books, "1", late),
                         "Book returned. Late fine: Rs 6.")

    def test_return_book_not_issued(self):
        self.assertEqual(borrow_service.return_book(self.books, "1", TODAY),
                         "This book was not issued.")

    def test_overdue_books(self):
        borrow_service.issue_book(self.books, self.members, "1", "M1", TODAY)
        self.assertEqual(borrow_service.overdue_books(self.books, TODAY + timedelta(days=14)), [])
        late = borrow_service.overdue_books(self.books, TODAY + timedelta(days=16))
        self.assertEqual([(book_id, fine) for book_id, _, fine in late], [("1", 4)])

    def test_cannot_delete_issued_book(self):
        borrow_service.issue_book(self.books, self.members, "1", "M1", TODAY)
        self.assertEqual(book_service.delete_book(self.books, "1"),
                         "Return the book before deleting it.")
        self.assertIn("1", self.books)

    def test_delete_book(self):
        self.assertEqual(book_service.delete_book(self.books, "1"), "Book deleted.")
        self.assertNotIn("1", database.load_books())


if __name__ == "__main__":
    unittest.main()