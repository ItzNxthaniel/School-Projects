# Nathaniel C. Moratto
# March 26th, 2025
# This script implements a simple library system where users can borrow and return books.
# The system keeps track of available books, borrowed books, and user history.

from Book import Book
from User import User

# List of books Book(title, author, copies available)
available_books = [
    Book("1984", "George Orwell", 3),
    Book("To Kill a Mockingbird", "Harper Lee", 2),
    Book("The Great Gatsby", "F. Scott Fitzgerald", 4),
    Book("Moby Dick", "Herman Melville", 1)
]

# List of users User(user_id, user_name)
users = [
    User("Alice"),
    User("Bob"),
    User("Charlie"),
    User("David")
]

# List of borrowed books
borrowed_books = []

def handleMainMenu(user_choice):
    match user_choice:
        case 1:
            print("".join([f"{i + 1}. {repr(book)}\n" for i, book in enumerate(available_books)]))
        case 2:
            handleBorrowBook()
        case 3:
            handleReturnBook()
        case 4:
            handleViewBorrowedBooks()
        case 5:
            return
        case _:
            handleMainMenu(int(input("\nInvalid choice. Try again: ")))


def mainMenu():
    print("\nLibrary System")
    print("\t1. View Books")
    print("\t2. Borrow Book")
    print("\t3. Return Book")
    print("\t4. View Borrowed Book")
    print("\t5. Exit")

    handleMainMenu(int(input("Enter choice: ")))

mainMenu()