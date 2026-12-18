class Ticket:
    """
    Class representing a ticket.

    :ivar ticket_id: The unique id of the ticket.
    :type ticket_id: str
    :ivar cost: The cost of the ticket.
    :type cost: float
    :ivar winning_emoji: The winning emoji of the ticket.
    :type winning_emoji: str
    :ivar scratch_emojis: The scratch emojis of the ticket.
    :type scratch_emojis: list
    """
    def __init__(self,
                 ticket_id: str,
                 cost: float,
                 winning_emoji: str,
                 scratch_emojis: list):
        """
        Initialise a Ticket.

        :param ticket_id: The unique id of the ticket.
        :type ticket_id:  str
        :param cost: The cost of the ticket.
        :type cost: float
        :param winning_emoji: The winning emoji of the ticket.
        :type winning_emoji: str
        :param scratch_emojis: The scratch emojis of the ticket.
        :type scratch_emojis: list
        """
        self.ticket_id = ticket_id
        self.cost = cost
        self.winning_emoji = winning_emoji
        self.scratch_emojis = scratch_emojis

def ticket_from_dict(ticket_dict: dict) -> Ticket:
    """
    Converts the dict inferred from the json database to a Ticket object.

    :param ticket_dict: A dictionary containing ticket information.
    :type ticket_dict: dict
    :return: The Ticket object from the dict.
    :rtype: Ticket
    """
    return Ticket(
        ticket_dict["id"],
        ticket_dict["cost"],
        ticket_dict["winning_emoji"],
        ticket_dict["scratch_emojis"]
    )