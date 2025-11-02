from book import Book
from member import Member
import os

class Library:
    """
    Represents the library management system.

    Attributes:
        books (list): List of Book instances.
        members (list): List of Member instances.
        transaction_history (list): List of transaction records.
        borrow_count (dict): Dictionary tracking borrow counts for books.
    """

    def __init__(self):
        """
        Initializes a Library instance.
        """
        self.books = []
        self.members = []
        self.transaction_history = []
        self.borrow_count = {}
        self.load_books()
        self.load_members()
        self.load_transactions()

    def add_book(self, book):
        """
        Adds a book to the library.

        Args:
            book (Book): The book to add.
        """
        self.books.append(book)
        self.save_books()

    def add_member(self, member):
        """
        Adds a member to the library.

        Args:
            member (Member): The member to add.
        """
        self.members.append(member)
        self.save_members()

    def display_all_books(self):
        """
        Displays information for all books in the library.
        """
        if not self.books:
            print("No books in the library.")
            return
        for book in self.books:
            book.display_info()

    def display_all_members(self):
        """
        Displays information for all members in the library.
        """
        if not self.members:
            print("No members in the library.")
            return
        for member in self.members:
            member.display_member_info()
            print()

    def borrow_transaction(self, member_id, book_title):
        """
        Handles borrowing a book.

        Args:
            member_id (str): ID of the member borrowing the book.
            book_title (str): Title of the book to borrow.

        Returns:
            str: Success or error message.
        """
        member = self.find_member_by_id(member_id)
        if not member:
            return "Member not found."

        book = self.find_book_by_title(book_title)
        if not book:
            return "Book not found."

        if member.borrow_book(book):
            self.transaction_history.append({
                'type': 'borrow',
                'member_id': member_id,
                'book_title': book_title,
                'timestamp': self.get_timestamp()
            })
            self.borrow_count[book_title] = self.borrow_count.get(book_title, 0) + 1
            self.save_members()
            self.save_transactions()
            return "Book borrowed successfully!"
        else:
            return "Book not available."

    def return_transaction(self, member_id, book_title):
        """
        Handles returning a book.

        Args:
            member_id (str): ID of the member returning the book.
            book_title (str): Title of the book to return.

        Returns:
            str: Success or error message.
        """
        member = self.find_member_by_id(member_id)
        if not member:
            return "Member not found."

        book = self.find_book_by_title(book_title)
        if not book:
            return "Book not found."

        if member.return_book(book):
            self.transaction_history.append({
                'type': 'return',
                'member_id': member_id,
                'book_title': book_title,
                'timestamp': self.get_timestamp()
            })
            self.save_members()
            self.save_transactions()
            return "Book returned successfully!"
        else:
            return "Book was not borrowed by this member."

    def find_member_by_id(self, member_id):
        """
        Finds a member by ID.

        Args:
            member_id (str): The member ID to search for.

        Returns:
            Member or None: The member if found, None otherwise.
        """
        for member in self.members:
            if member.member_id == member_id:
                return member
        return None

    def find_book_by_title(self, title):
        """
        Finds a book by title.

        Args:
            title (str): The book title to search for.

        Returns:
            Book or None: The book if found, None otherwise.
        """
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def save_books(self):
        """
        Saves books data to books.txt.
        """
        with open('books.txt', 'w') as f:
            for book in self.books:
                f.write(f"{book.book_id},{book.title},{book.author},{book.available_copies}\n")

    def load_books(self):
        """
        Loads books data from books.txt.
        """
        if not os.path.exists('books.txt'):
            return
        with open('books.txt', 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) == 4:
                    book_id, title, author, copies = parts
                    self.books.append(Book(book_id, title, author, int(copies)))

    def save_members(self):
        """
        Saves members data to members.txt.
        """
        with open('members.txt', 'w') as f:
            for member in self.members:
                borrowed = ','.join(member.borrowed_books)
                f.write(f"{member.member_id},{member.name},{borrowed}\n")

    def load_members(self):
        """
        Loads members data from members.txt.
        """
        if not os.path.exists('members.txt'):
            return
        with open('members.txt', 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) >= 2:
                    member_id, name = parts[0], parts[1]
                    borrowed = parts[2:] if len(parts) > 2 else []
                    member = Member(member_id, name)
                    member.borrowed_books = borrowed
                    self.members.append(member)

    def save_transactions(self):
        """
        Saves transaction history to transactions.txt.
        """
        with open('transactions.txt', 'w') as f:
            for transaction in self.transaction_history:
                f.write(f"{transaction['type']},{transaction['member_id']},{transaction['book_title']},{transaction['timestamp']}\n")

    def load_transactions(self):
        """
        Loads transaction history from transactions.txt.
        """
        if not os.path.exists('transactions.txt'):
            return
        with open('transactions.txt', 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) == 4:
                    trans_type, member_id, book_title, timestamp = parts
                    self.transaction_history.append({
                        'type': trans_type,
                        'member_id': member_id,
                        'book_title': book_title,
                        'timestamp': timestamp
                    })
                    if trans_type == 'borrow':
                        self.borrow_count[book_title] = self.borrow_count.get(book_title, 0) + 1

    def get_most_borrowed_book(self):
        """
        Gets the most borrowed book.

        Returns:
            str: Information about the most borrowed book or a message if none.
        """
        if not self.borrow_count:
            return "No borrowing history available."
        most_borrowed = max(self.borrow_count, key=self.borrow_count.get)
        count = self.borrow_count[most_borrowed]
        return f"Most borrowed book: {most_borrowed} (borrowed {count} times)"

    def display_transaction_history(self):
        """
        Displays the transaction history.
        """
        if not self.transaction_history:
            print("No transaction history available.")
            return
        print("Transaction History:")
        for transaction in self.transaction_history:
            print(f"{transaction['timestamp']} - {transaction['type'].capitalize()}: {transaction['member_id']} - {transaction['book_title']}")

    def search_books_by_author(self, author):
        """
        Searches and displays books by author.

        Args:
            author (str): The author to search for.
        """
        found_books = [book for book in self.books if book.author.lower() == author.lower()]
        if not found_books:
            print(f"No books found by author: {author}")
            return
        print(f"Books by {author}:")
        for book in found_books:
            book.display_info()

    def get_timestamp(self):
        """
        Gets a simple timestamp string.

        Returns:
            str: Current timestamp.
        """
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
