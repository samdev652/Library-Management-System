SMART LIBRARY MANAGEMENT SYSTEM
================================

This is a Python-based library management system that demonstrates Object-Oriented Programming (OOP) principles including Encapsulation, Inheritance, Polymorphism, and Abstraction.

FEATURES:
---------
- Add and manage books with ID, title, author, and available copies
- Add and manage library members
- Borrow and return books with transaction tracking
- Display all books and members
- Track and display the most borrowed book
- View transaction history
- Search books by author
- Persistent data storage using text files

HOW TO RUN THE PROGRAM:
-----------------------
1. Ensure you have Python 3.x installed on your system.
2. Place all the following files in the same directory:
   - main.py (main program file)
   - book.py (Book class)
   - member.py (Member class)
   - library.py (Library class)
3. Open a terminal/command prompt and navigate to the directory containing the files.
4. Run the program using the command: python main.py
5. Follow the on-screen menu to interact with the system.

FILE STRUCTURE:
---------------
- main.py: Contains the menu-driven interface and main program logic
- book.py: Defines the Book class with book-related functionality
- member.py: Defines the Member class with member-related functionality
- library.py: Defines the Library class managing books, members, and transactions
- books.txt: Stores book data persistently (created automatically)
- members.txt: Stores member data persistently (created automatically)
- transactions.txt: Stores transaction history (created automatically)
- README.txt: This file with instructions

ASSUMPTIONS:
------------
- Book titles are unique (case-insensitive search)
- Member IDs are unique
- Book IDs are unique
- Available copies cannot go below 0
- Data is stored in plain text files in the same directory as the program
- Program handles basic error cases like invalid inputs and missing data

ADDITIONAL FEATURES:
--------------------
- Most Borrowed Book: Tracks and displays the book that has been borrowed the most times
- Transaction History: Maintains a log of all borrow and return transactions with timestamps
- Search by Author: Allows searching for books by a specific author

TECHNICAL DETAILS:
------------------
- Uses OOP principles with proper encapsulation
- Implements file I/O for data persistence
- Includes error handling for user inputs
- Follows PEP 8 coding standards
- Uses datetime module for transaction timestamps

EXITING THE PROGRAM:
--------------------
Select option 10 from the main menu to exit the program safely. All data will be automatically saved to the respective text files.
