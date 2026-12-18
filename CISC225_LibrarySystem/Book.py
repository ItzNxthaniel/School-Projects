# Nathaniel C. Moratto
# March 26th, 2025
# Book Class

class Book:
    def __init__(self, book_name, book_author, quantity):
        self.book_name = book_name
        self.book_author = book_author
        self.quantity = quantity

    def __repr__(self):
        return f"{self.book_name} by {self.book_author} ({self.quantity} copies)"