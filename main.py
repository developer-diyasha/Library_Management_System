import book
import member
from database import load_books, load_members


def main():
    books = load_books()
    members = load_members()
    actions = {
        "1": lambda: book.add_book(books),
        "2": lambda: book.view_books(books),
        "3": lambda: book.search_books(books),
        "4": lambda: book.issue_book(books, members),
        "5": lambda: book.return_book(books),
        "6": lambda: book.delete_book(books),
        "7": lambda: member.add_member(members),
        "8": lambda: member.view_members(members, books),
        "9": lambda: member.delete_member(members, books),
        "10": lambda: book.show_overdue(books),
    }
    while True:
        print("\n===== Library Management System =====")
        print("1. Add book\n2. View all books\n3. Search book")
        print("4. Issue book\n5. Return book\n6. Delete book")
        print("7. Add member\n8. View members\n9. Delete member\n10. Overdue books\n11. Exit")
        choice = input("Enter choice (1-11): ").strip()
        if choice == "11":
            print("Goodbye!")
            break
        elif choice in actions:
            actions[choice]()
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()