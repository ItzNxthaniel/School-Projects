class User:
    """
    Class representing a user.

    :ivar user_id: The user's unique ID.
    :type user_id: int
    :ivar username: The user's username.
    :type username: str
    :ivar balance: The user's balance.
    :type balance: float
    :ivar profit: The user's profit.
    :type profit: float
    :ivar tickets_bought: The total amount of bought tickets.
    :type tickets_bought: int
    :ivar tickets_won: The amount of tickets won.
    :type tickets_won: int
    :ivar tickets_lost: The amount of tickets lost.
    :type tickets_lost: int
    :ivar tickets: The user's inventory of tickets.
    :type tickets: list
    """
    def __init__(self,
                 user_id: int,
                 username: str,
                 balance: float = 15.00,
                 profit: float = 0.00,
                 tickets_bought: int = 0,
                 tickets_won: int = 0,
                 tickets_lost: int = 0,
                 tickets: list = None):
        """
        Initialise a user.

        :param user_id: The user's unique ID.
        :type user_id: int
        :param username: The user's username.
        :type username: str
        :param balance: The user's balance.
        :type balance: float
        :param profit: The user's profit.
        :type profit: float
        :param tickets_bought: The total amount of bought tickets.
        :type tickets_bought: int
        :param tickets_won: The amount of tickets won.
        :type tickets_won: int
        :param tickets_lost: The amount of tickets lost.
        :type tickets_lost: int
        :param tickets: the user's inventory of tickets.
        :type tickets: int
        """
        if tickets is None:
            tickets = []
        self.user_id = user_id
        self.username = username
        self.balance = balance
        self.profit = profit
        self.tickets_bought = tickets_bought
        self.tickets_won = tickets_won
        self.tickets_lost = tickets_lost
        self.tickets = tickets

def user_from_dict(user_dict: dict) -> User:
    """
    Converts the dict inferred from the json database into a User Object.

    :param user_dict: A dictionary containing user information.
    :type user_dict: dict
    :return: The User object.
    :rtype: User
    """
    return User(
        user_dict["user_id"],
        user_dict["username"],
        user_dict["balance"],
        user_dict["profit"],
        user_dict["tickets_bought"],
        user_dict["tickets_won"],
        user_dict["tickets_lost"],
        user_dict["tickets"]
    )