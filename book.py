class Book:
    """
    Represents a book in the library system.

    Attributes:
        book_id (str): Unique identifier for the book.
        title (str): Title of the book.
        author (str): Author of the book.
        available_copies (int): Number of available copies.
    """

    def __init__(self, book_id, title, author, available_copies):
        """
        Initializes a Book instance.

        Args:
            book_id (str): Unique identifier for the book.
            title (str): Title of the book.
            author (str): Author of the book.
            available_copies (int): Number of available copies.
        """
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available_copies = available_copies

    def display_info(self):
        """
        Displays the book's information.
        """
        print(f"Book ID: {self.book_id} | Title: {self.title} | Author: {self.author} | Available: {self.available_copies}")

    def update_copies(self, number):
        """
        Updates the available copies by the given number.

        Args:
            number (int): Number to add (positive) or subtract (negative) from available copies.
        """
        self.available_copies += number
        if self.available_copies < 0:
            self.available_copies = 0  # Prevent negative copies
