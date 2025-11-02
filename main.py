from library import Library
from book import Book
from member import Member

def main():
    """
    Main function to run the Smart Library Management System.
    """
    library = Library()

    while True:
        print("\n===== SMART LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add New Book")
        print("2. Add New Member")
        print("3. Display All Books")
        print("4. Display All Members")
        print("5. Borrow Book")
        print("6. Return Book")
        print("7. Display Most Borrowed Book")
        print("8. Display Transaction History")
        print("9. Search Books by Author")
        print("10. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if choice == 1:
            # Add New Book
            book_id = input("Enter Book ID: ")
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            try:
                available_copies = int(input("Enter Available Copies: "))
                book = Book(book_id, title, author, available_copies)
                library.add_book(book)
                print("Book added successfully!")
            except ValueError:
                print("Invalid number for available copies.")

        elif choice == 2:
            # Add New Member
            member_id = input("Enter Member ID: ")
            name = input("Enter Name: ")
            member = Member(member_id, name)
            library.add_member(member)
            print("Member added successfully!")

        elif choice == 3:
            # Display All Books
            library.display_all_books()

        elif choice == 4:
            # Display All Members
            library.display_all_members()

        elif choice == 5:
            # Borrow Book
            member_id = input("Enter Member ID: ")
            book_title = input("Enter Book Title: ")
            result = library.borrow_transaction(member_id, book_title)
            print(result)

        elif choice == 6:
            # Return Book
            member_id = input("Enter Member ID: ")
            book_title = input("Enter Book Title: ")
            result = library.return_transaction(member_id, book_title)
            print(result)

        elif choice == 7:
            # Display Most Borrowed Book
            result = library.get_most_borrowed_book()
            print(result)

        elif choice == 8:
            # Display Transaction History
            library.display_transaction_history()

        elif choice == 9:
            # Search Books by Author
            author = input("Enter Author Name: ")
            library.search_books_by_author(author)

        elif choice == 10:
            # Exit
            print("Thank you for using the Smart Library Management System!")
            break

        else:
            print("Invalid choice. Please select a number between 1 and 10.")

if __name__ == "__main__":
    main()
