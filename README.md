# Library Management System

A console-based Library Management System written in **Python** that uses an **SQLite** database. It helps a small library manage its books and members, issue and return books, and calculate late fines.

## Features

- **Books:** add, view all, search by title or author, delete
- **Members:** add, view (with number of books issued), delete
- **Issue and return:** every issued book gets a due date
- **Rules:**
  - A loan lasts 14 days
  - One member can hold at most 3 books at a time
  - A late fine of Rs 2 per day is shown when a book is returned
  - A book that is issued cannot be deleted
  - A member who still has books cannot be deleted
- **Overdue report:** lists late books with the member and the fine
- **Saved data:** records stay saved after you close the program

## Technologies Used

- Python 3
- SQLite (`sqlite3`, built into Python)
- `unittest` for testing

No external packages are needed.

## Getting Started

1. Install [Python 3](https://www.python.org/downloads/).
2. Download or clone this repository:
   ```bash
   git clone https://github.com/YOUR-USERNAME/library-management-system.git
   cd library-management-system
   ```
3. Run the program:
   ```bash
   python main.py
   ```
   On Mac or Linux, use `python3 main.py`.

The `library.db` database file is created automatically the first time you run the program.
<img width="715" height="897" alt="image" src="https://github.com/user-attachments/assets/b1e432fc-2118-4434-9454-5ea0d7e1d0c1" />


## How to Use

When the program starts, you will see this menu. Type a number and press Enter.

```
===== Library Management System =====
1. Add book
2. View all books
3. Search book
4. Issue book
5. Return book
6. Delete book
7. Add member
8. View members
9. Delete member
10. Overdue books
11. Exit
```

A simple first try:

1. Choose **7** and add a member (for example, ID `M1`).
2. Choose **1** and add a book (for example, ID `B1`).
3. Choose **4** to issue book `B1` to member `M1`. The due date is shown.
4. Choose **2** to see that the book is now issued.
5. Choose **5** to return the book.

## Running the Tests

```bash
python -m unittest -v
```

The tests use a temporary database, so your real library data is not changed.

## Project Structure

```
library-management-system/
├── main.py             # Menu and program start
├── book.py             # Asks for book input and prints results
├── book_service.py     # Rules for adding, searching and deleting books
├── borrow_service.py   # Rules for issuing, returning, due dates and fines
├── member.py           # Member actions
├── database.py         # SQLite storage
├── test_library.py     # Automated tests
├── requirements.txt    # No external packages needed
└── README.md
```

How the files work together:

```
main.py -> book.py -> book_service.py ---+
                   -> borrow_service.py -+-> database.py
           member.py --------------------+
```

## Settings

You can change the loan period, book limit and fine at the top of `borrow_service.py`:

```python
LOAN_DAYS = 14
MAX_BOOKS = 3
FINE_PER_DAY = 2
```

## Future Improvements

- Check that phone numbers contain only digits
- Add a login for the librarian
- Show a member's full borrowing history
- Add a graphical interface

## Author

Diyasha Bhandari
