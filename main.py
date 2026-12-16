
from books import (
    add_book,
    get_all_books,
    search_book,
    update_book,
    delete_book
)

from members import (
    register_member,
    get_all_members,
    search_member,
    update_member,
    delete_member
)

from borrowings import (
    borrow_book,
    return_book,
    get_active_borrowings,
    get_borrowing_history
)


def show_books():
    for book in get_all_books():
        print(book)


def show_members():
    for member in get_all_members():
        print(member)


def main():
    while True:
        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Update Book")
        print("5. Delete Book")
        print("6. Register Member")
        print("7. View Members")
        print("8. Search Member")
        print("9. Update Member")
        print("10. Delete Member")
        print("11. Borrow Book")
        print("12. Return Book")
        print("13. View Active Borrowings")
        print("14. View Member Borrowing History")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        try:
            if choice == "1":
                title = input("Book title: ")
                author = input("Author: ")
                copies = int(input("Total copies: "))

                if add_book(title, author, copies):
                    print("Book added successfully.")
                else:
                    print("Invalid book data.")

            elif choice == "2":
                show_books()

            elif choice == "3":
                title = input("Enter book title: ")
                print(search_book(title))

            elif choice == "4":
                book_id = int(input("Book ID: "))
                title = input("New title: ")
                author = input("New author: ")
                copies = int(input("New total copies: "))

                if update_book(book_id, title, author, copies):
                    print("Book updated successfully.")
                else:
                    print("Update failed.")

            elif choice == "5":
                book_id = int(input("Book ID: "))

                if delete_book(book_id):
                    print("Book deleted successfully.")
                else:
                    print("Delete failed.")

            elif choice == "6":
                name = input("Member name: ")
                email = input("Member email: ")

                if register_member(name, email):
                    print("Member registered successfully.")
                else:
                    print("Registration failed.")

            elif choice == "7":
                show_members()

            elif choice == "8":
                name = input("Member name: ")
                print(search_member(name))

            elif choice == "9":
                member_id = int(input("Member ID: "))
                name = input("New name: ")
                email = input("New email: ")

                if update_member(member_id, name, email):
                    print("Member updated successfully.")
                else:
                    print("Update failed.")

            elif choice == "10":
                member_id = int(input("Member ID: "))

                if delete_member(member_id):
                    print("Member deleted successfully.")
                else:
                    print("Delete failed.")

            elif choice == "11":
                member_id = int(input("Member ID: "))
                book_id = int(input("Book ID: "))

                if borrow_book(member_id, book_id):
                    print("Book borrowed successfully.")
                else:
                    print("Borrowing failed.")

            elif choice == "12":
                borrowing_id = int(input("Borrowing ID: "))

                if return_book(borrowing_id):
                    print("Book returned successfully.")
                else:
                    print("Return failed.")

            elif choice == "13":
                print(get_active_borrowings())

            elif choice == "14":
                member_id = int(input("Member ID: "))
                print(get_borrowing_history(member_id))

            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()
