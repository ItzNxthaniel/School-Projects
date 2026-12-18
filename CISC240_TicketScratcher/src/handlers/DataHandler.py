# Nathaniel C. Moratto
# Sept. 25th, 2025
# PuttingItTogether - DataHandler Class

# Imports
import json
from pathlib import Path
from util import User, user_from_dict, Ticket, ticket_from_dict

# Consts
DB_FILE = Path("./data/database.json")
DB_DEFAULT = {
    "users": [],
    "tickets": []
}


class DataHandler:
    """
    A handler class for the database.

    :ivar users: The list of users.
    :type users: list | None
    :ivar tickets: The list of tickets.
    :type tickets: list | None
    """
    def __init__(self):
        """DataHandler constructor, which will double-check that the data folder and database.json file exists.        """
        DB_FILE.parent.mkdir(parents=True, exist_ok=True)
        self.users = None
        self.tickets = None

        if not DB_FILE.exists():
            with open(DB_FILE, "w") as dbFile:
                json.dump(DB_DEFAULT, dbFile, indent=4)

    def read_data(self):
        """Reads the data from the database and sets the user and ticket lists."""
        with open(DB_FILE, "r") as dbFile:
            db = json.load(dbFile)
            self.users = db.get("users")
            self.tickets = db.get("tickets")

    def update_user(self, updated_user: User):
        """
        Updates the user information.

        :param updated_user: The user to update.
        :type updated_user: User
        """
        for i, user in enumerate(self.users):
            if user["user_id"] == updated_user.user_id:
                self.users[i] = {
                    "user_id": user["user_id"],
                    "username": user["username"],
                    "password": user["password"],
                    "balance": updated_user.balance,
                    "profit": updated_user.profit,
                    "tickets_bought": updated_user.tickets_bought,
                    "tickets_won": updated_user.tickets_won,
                    "tickets_lost": updated_user.tickets_lost,
                    "tickets": updated_user.tickets
                }

    def save_data(self, user: User = None):
        """
        Saves the whole dataset to the database.

        :param user: The user to save. (optional: None)
        :type user: User | None
        """
        if user is not None: self.update_user(user)

        with open(DB_FILE, "w") as dbFile:
            json.dump({"users": self.users, "tickets": self.tickets}, dbFile, indent=4)

    def register_user(self, user: User, password: str):
        """
        Adds a new user to the database.

        :param user: The user to register.
        :type user: User
        :param password: The hashed password to store.
        :type password: str
        """
        self.users.append({
            "user_id": user.user_id,
            "username": user.username,
            "password": password,
            "balance": user.balance,
            "profit": user.profit,
            "tickets_bought": user.tickets_bought,
            "tickets_won": user.tickets_won,
            "tickets_lost": user.tickets_lost,
            "tickets": user.tickets
        })
        self.save_data()

    def auth_user(self, username: str, password: str) -> User | None:
        """
        Authenticates a user against the database.

        :param username: The username of the user.
        :type username: str
        :param password: The hashed password of the user.
        :type password: str
        :return: User or None if the user was not found.
        :rtype: User | None
        """
        user = next((u for u in self.users if u["username"] == username and u["password"] == password), None)

        if not user:
            return None

        return user_from_dict(user)

    def get_ticket(self, ticket_id: str) -> Ticket | None :
        """
        Gets a ticket from the database.

        :param ticket_id: The unique id of the ticket.
        :type ticket_id: str
        :return: Ticket or None if the ticket was not found.
        :rtype: Ticket | None
        """
        ticket = next((t for t in self.tickets if t["id"] == ticket_id), None)

        if not ticket:
            return None

        return ticket_from_dict(ticket)
