from util import Ticket
from colorama import Fore

from util import GameTicket
from main import clear_console

class GameHandler:
    """
    A class to handle gameplay.

    :ivar ticket: The ticket to be played.
    :type ticket: Ticket
    :ivar gameTicket: The game ticket being played.
    :type gameTicket: GameTicket
    """
    def __init__(self, ticket: Ticket):
        """
        Initializes the game handler.

        :param ticket: The ticket to be played.
        :type ticket: Ticket
        """
        self.ticket = ticket
        self.gameTicket = GameTicket(ticket)

    def display_ticket(self):
        """
        Displays the game ticket, and reveals emojis based on if they have been scratched.
        """
        print("Play Board:")
        for i in range(0, len(self.ticket.scratch_emojis), 3):
            row = []
            for j in range(i, min(i + 3, len(self.ticket.scratch_emojis))):
                if self.gameTicket.index_revealed[j]:
                    row.append(f"[{self.ticket.scratch_emojis[j]}]")
                else:
                    row.append("[X]")

            print(" ".join(row))

    def display_instructions(self, show_win_instructions: bool = True, show_play_instructions: bool = False):
        """
        Displays the win and play instructions.

        :param show_win_instructions: Whether the win instructions should be displayed.
        :type show_win_instructions: bool
        :param show_play_instructions: Whether the play instructions should be displayed.
        :type show_play_instructions: bool
        """
        if show_win_instructions or show_play_instructions:
            print("\nInstructions:")

        if show_win_instructions:
            print("\tHow to Win:")
            print("\t\tMatch your winning emoji in the slots, and your winnings will be the ticket cost * how many you matched, plus 1.")
            print("\t\tNo match: No Win! 🥲")

        if show_play_instructions:
            print(f"\tHow to Play:")
            print(f"\t\tYour input should be 1-{len(self.ticket.scratch_emojis)}, based on what cell you want to scratch.")
            print("The following is an example of the play table with numbers:")
            print("\t\t[1] [2] [3]"
                  "\n\t\t[4] [5] [6]")

    def scratch_ticket(self) -> GameTicket:
        """
        Main scratch ticket function.

        Keeps looping as long as there is scratchable cells.
        Each time we call GameHandler#display_ticket() and GameHandler#display_instructions().

        Contains a loop for userinput:
            Makes sure the cell is within range and has not been scratched.
            If it's valid then it sets the scratched state to True

        :return: The finalized game ticket.
        :rtype: GameTicket
        """
        while False in self.gameTicket.index_revealed:
            clear_console()
            print(f"{Fore.GREEN}._- "
                  f"{Fore.RED}S{Fore.YELLOW}c{Fore.GREEN}r{Fore.BLUE}a{Fore.CYAN}t{Fore.MAGENTA}c{Fore.WHITE}h{Fore.RED}i{Fore.YELLOW}n{Fore.BLUE}g{Fore.GREEN}"
                  f" Time! -_.{Fore.RESET}")
            print(f"{Fore.YELLOW}Your lucky winning emoji:{Fore.RESET} {self.ticket.winning_emoji}")
            self.display_ticket()
            self.display_instructions(show_play_instructions = self.gameTicket.index_revealed.count(True) == 0)

            user_input = int(input("\n\nPlease enter what cell you would like to scratch: "))
            while (user_input < 1 or user_input > len(self.gameTicket.index_revealed)) or self.gameTicket.index_revealed[user_input-1] == True:
                user_input = int(input("Invalid choice, either already scratched or not a valid cell. Please try again: "))

            self.gameTicket.index_revealed[user_input-1] = True

        clear_console()
        print(f"{Fore.YELLOW}Your lucky winning emoji:{Fore.RESET} {self.ticket.winning_emoji}")
        self.display_ticket()
        return self.gameTicket