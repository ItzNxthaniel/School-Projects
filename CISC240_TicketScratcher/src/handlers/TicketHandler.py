from .DataHandler import DataHandler
import random
from util import Ticket, CryptoHash

emojis = ["💞", "😎", "😜", "😀", "💵"]

class TicketHandler:
    """
    A class to handle generating new tickets.
    """
    def __init__(self, dataHandler: DataHandler):
        """
        Initializes a new TicketHandler which a reference to the dataHandler object.

        :param dataHandler: The dataHandler object originally created back in main.
        :type dataHandler: DataHandler
        """
        self.ticket_cost = 2
        self.dataHandler = dataHandler

    def generate_ticket(self) -> Ticket:
        """
        Generates a new ticket, and checks it's existence in the database.
        If it doesn't exist, then we'll add it to the database, otherwise, return the ticket.

        :return: The generated ticket.
        :rtype: Ticket
        """
        winning_emoji = random.choice(emojis)

        weights = [0.25 if emoji == winning_emoji else 1 for emoji in emojis]
        scratch_emojis = random.choices(emojis, weights=weights, k=6)
        ticket_id = CryptoHash(winning_emoji + "".join(scratch_emojis))

        ticket = self.dataHandler.get_ticket(ticket_id)
        if ticket is None:
            ticket = Ticket(ticket_id, self.ticket_cost, winning_emoji, scratch_emojis)
            self.dataHandler.tickets.append({
                "id": ticket_id,
                "cost": self.ticket_cost,
                "winning_emoji": winning_emoji,
                "scratch_emojis": scratch_emojis
            })

        return ticket