from .TicketUtil import Ticket

class GameTicket:
    """
    Class representing a game ticket in play.

    :ivar index_revealed: A list of booleans indicating if an index has been scratched.
    :type index_revealed: list
    :ivar ticket: The ticket to be played.
    :type ticket: Ticket
    """
    def __init__(self, ticket: Ticket):
        """
        :param ticket: The ticket to be played.
        :type ticket: Ticketed
        """
        self.ticket = ticket
        self.index_revealed = [False] * len(ticket.scratch_emojis)