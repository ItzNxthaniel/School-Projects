class User:
    def __init__(self, user_name):
        self.name = user_name
        self.borrowed_books = []
        self.history = []