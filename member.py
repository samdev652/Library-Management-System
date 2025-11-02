class Member:
    """
    Represents a library member.

    Attributes:
        member_id (str): Unique identifier for the member.
        name (str): Name of the member.
        borrowed_books (list): List of borrowed book titles.
    """

    def __init__(self, member_id, name):
        """
        Initializes a Member instance.

        Args:
            member_id (str): Unique identifier for the member.
            name (str): Name of the member.
        """
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book):
        """
        Borrows a book if available.

        Args:
            book (Book): The book to borrow.

        Returns:
            bool: True if borrowing was successful, False otherwise.
        """
        if book.available_copies > 0:
            book.update_copies(-1)
            self.borrowed_books.append(book.title)
            return True
        return False

    def return_book(self, book):
        """
        Returns a borrowed book.

        Args:
            book (Book): The book to return.

        Returns:
            bool: True if returning was successful, False otherwise.
        """
        if book.title in self.borrowed_books:
            book.update_copies(1)
            self.borrowed_books.remove(book.title)
            return True
        return False

    def display_member_info(self):
        """
        Displays the member's information and borrowed books.
        """
        print(f"Member ID: {self.member_id} | Name: {self.name}")
        if self.borrowed_books:
            print("Borrowed Books:")
            for book in self.borrowed_books:
                print(f"  - {book}")
        else:
            print("No borrowed books.")
