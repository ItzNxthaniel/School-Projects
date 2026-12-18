# Nathaniel C. Moratto
# Sept. 25th, 2025
# Putting It Together: CISC240

# External Imports
from colorama import Fore
import re

# Project Imports
from handlers import DataHandler, TicketHandler, GameHandler
from util import User, Ticket, GameTicket, CryptoHash

# Variables
dataHandler: DataHandler | None = None
activeUser: User | None = None
tickerHandler: TicketHandler | None = None

# CONSTS
USERNAME_REGEX = "^[a-zA-Z0-9_-]{5,32}$"
PASSWORD_REGEX = "(?=.*[a-z])(?=.*[A-Z])(?=.*\\d)(?=.*[!@#$%^&*()_+])[a-zA-Z0-9!@#$%^&*()_+-=]{8,}"

# Helper Functions
def clear_console():
    """Clears the console"""
    print("\033c", end="")

def user_pass_input() -> tuple[str, str]:
    """
    Prompts the user for username/password input
    Loops on both prompts until the input is correct.

    :return: A tuple of the username and password
    :rtype: str, str
    """
    username_input = input(f"\nUsername: ")
    while not re.search(USERNAME_REGEX, username_input):
        username_input = input(f"Username didn't match requirements, try again: ")

    password_input = input(f"Password: ")
    while not re.search(PASSWORD_REGEX, password_input):
        password_input = input(f"Password didn't match requirements, try again: ")

    return (username_input, password_input)

# Functionality Functions
def login(first_login: bool = True, should_clear = True, username: str = None, password: str = None):
    """
    Calls user_pass_input() to prompt the user for the login if username and password are not provided.
    Then auths the user in the data.

    :param first_login: Whether this is the users first login attempt. (default: True)
    :type first_login: bool, optional
    :param should_clear: Whether the console should be cleared. (default: True)
    :type should_clear: bool, optional
    :param username: Autofilled Username Value (default: None)
    :type username: str, optional
    :param password: Autofilled Password Value (default: None)
    :type password: str, optional
    """
    global dataHandler, activeUser

    if should_clear: clear_console()
    if not first_login: print("Not a valid login, please try again.")
    if username is None and password is None:
        print("Please login to continue.")
        (username, password) = user_pass_input()

    activeUser = dataHandler.auth_user(username, CryptoHash(password))

    if activeUser is None:
        login(first_login = False)

def register(username: str, password: str):
    """
    Calls user_pass_input() to prompt the user for username and password.
    Then creates a new user in the database.

    :param username: Autofilled Username Value
    :type username: str
    :param password: Autofilled Password Value
    :type password: str
    """
    global dataHandler, activeUser

    if len(dataHandler.users) <= 0:
        id = 1
    else:
        id = len(dataHandler.users) + 1

    activeUser = User(id, username)
    dataHandler.register_user(activeUser, CryptoHash(password))

    login(
        should_clear = False,
        username = username,
        password = password
    )

def signup():
    """
    Prints the criteria for username/password.

    Calls user_pass_input() to prompt the user for username and password.
    Then calls register() to register a new user.
    """
    global dataHandler, activeUser
    print("\nPlease enter a username and password, matching the following criteria:")
    print("\tUsername: Must be between 5-32 characters long, and only contain letters, numbers, _ and -.")
    print("\tPassword: Must be at least 8 characters long, and contain at least one uppercase letter, one lowercase letter, one number, and one special character.")

    (username, password) = user_pass_input()

    clear_console()
    register(username, password)

def buy_ticket():
    """
    Checks to make sure if the user has enough money to buy a ticket.
    Then creates a new ticket by calling TicketHandler#generate_ticket()

    Modifies the user's data to subtract the cost from their balance, increase bought count, and add it to their inventory.

    Then calls DataHandler#save_data()
    """
    global tickerHandler, dataHandler
    clear_console()

    if activeUser.balance < tickerHandler.ticket_cost:
        print(f"You do not have enough money to purchase a new ticket, you need to scratch some tickets.")
        input("Press enter to return to the main menu.")
        mainMenu()

    ticket: Ticket = tickerHandler.generate_ticket()
    activeUser.balance -= tickerHandler.ticket_cost
    activeUser.tickets_bought += 1
    activeUser.tickets.append({
        "id": ticket.ticket_id,
        "scratched": False,
        "winnings": 0.00
    })
    dataHandler.save_data(activeUser)

    print(f"You have bought a ticket for ${tickerHandler.ticket_cost:.2f}!")
    input("Press enter to return to the main menu.")
    mainMenu()

def handle_game(ticket: Ticket):
    """
    Creates a new Game Handler for the specific ticket, then calls GameHandler#scratch_ticket() to begin the game.

    Waits for a response, finds it in the user's inventory and set scratched to True.
    Calculates if they won based on if Ticket#winning_emoji is in Ticket#scratch_emojis (gets a count of how many)
    The count of matching emojis, becomes their multiplier.

    If they won, we add to their balance, increase their profit stat, increase their tickets won stat, and then set the
    tickets winnings.
    If they lost, we increase ticket lost stat.

    Finally, we save the data.

    :param ticket: The Ticket to be played on.
    :type ticket: Ticket
    """
    gameHandler = GameHandler(ticket)
    gameTicket: GameTicket = gameHandler.scratch_ticket()

    userTicket = next((ticket for ticket in activeUser.tickets if ticket["id"] == gameTicket.ticket.ticket_id), None)
    userTicket["scratched"] = True

    matching = gameTicket.ticket.scratch_emojis.count(gameTicket.ticket.winning_emoji)
    if (matching) > 0:
        print(f"{Fore.GREEN}\nCongratulations! You won! What did you win though?{Fore.RESET}")
        profit = (gameTicket.ticket.cost * matching) + 1.00
        print(f"Well you matched {Fore.YELLOW}{matching}{Fore.RESET}, that means your total winnings are: ${profit:.2f}")

        activeUser.balance += profit
        activeUser.profit += profit
        activeUser.tickets_won +=1
        userTicket["winnings"] = profit
    else:
        print(f"{Fore.RED}\nUnfortuantely, you did not win! Better luck next time!{Fore.RESET}")
        activeUser.tickets_lost += 1

    dataHandler.save_data(activeUser)
    input("Press enter to return to the main menu.")
    mainMenu()

def scratch_ticket():
    """
    Makes sure the user has tickets to scratch.

    Gets the ticket from the database using the Ticker#ticked_id, and then calls handle_game() to begin the game.
    """
    global tickerHandler

    tickets = [ticket for ticket in activeUser.tickets if ticket["scratched"] == False]
    if len(tickets) <= 0:
        clear_console()
        print(f"You do not have any scratchable tickets, you need to buy some.")
        input("Press enter to return to the main menu.")
        mainMenu()

    ticketId: str = tickets[0]["id"]
    ticket: Ticket = dataHandler.get_ticket(ticketId)
    if ticket is None:
        clear_console()
        print(f"{Fore.RED} Somehow the ticket doesn't exist in the database. This means something is wrong, exiting the program.{Fore.RESET}")
        exit(1)

    handle_game(ticket)

def view_inventory():
    """
    Checks to make sure the user has tickets to view.

    Then iterates across all of them to print out the stats on each ticket.
    Each ticket calls DataHandler#get_ticket() to receive details on the winning emoji and the scratch emojis.
    """
    clear_console()
    if len(activeUser.tickets) <= 0:
        print(f"{Fore.RED}You do not have any tickets! Go buy some!{Fore.RESET}")
        input("Press enter to return to the main menu!")
        mainMenu()

    print("Your Tickets: ")
    for i, userTicket in enumerate(activeUser.tickets):
        ticket = dataHandler.get_ticket(userTicket["id"])
        print(f"{'\n' if i > 0 else ''}Ticket {i + 1}:")
        print(f"\tWinning Emoji: {ticket.winning_emoji}")
        print(f"\tScratch Emojis: {" | ". join(ticket.scratch_emojis)}")
        print(f"\tScratched: {Fore.GREEN if userTicket["scratched"] else Fore.RED}{userTicket["scratched"]}{Fore.RESET}")
        print(f"\tWinnings: {Fore.GREEN if userTicket["winnings"] >= 1.00 else Fore.RED}${userTicket["winnings"]:.2f}{Fore.RESET}")

    input("Press enter to return to the main menu!")
    mainMenu()

def view_stats():
    """
    And then prints out the stats of the user.
    First calculates the user's WL ratio for viewing pleasure.
    """
    wl_ratio = None

    if activeUser.tickets_lost == 0:
        wl_ratio = float('inf') if activeUser.tickets_won > 0 else 0
    else:
        wl_ratio = activeUser.tickets_won / activeUser.tickets_lost

    wl_ratio = f"{wl_ratio:.2f}" if wl_ratio != float('inf') else "♾️"

    clear_console()
    print(f"{activeUser.username}'s Stats:")
    print(f"\tBalance: ${activeUser.balance:.2f}")
    print(f"\tTotal Profit: ${activeUser.profit:.2f}")
    print(f"\tTotal Tickets Bought: {activeUser.tickets_bought}")
    print(f"\tTotal Tickets Won: {activeUser.tickets_won}")
    print(f"\tTotal Tickets Lost: {activeUser.tickets_lost}")
    print(f"\tWin/Loss Ratio: {wl_ratio}")
    input("\nPress enter to return.")

    mainMenu()

def logout():
    global activeUser
    """
    Logs the user out by setting activeUser to None then going to the Welcome screen.
    :return:
    :rtype:
    """
    activeUser = None
    clear_console()
    welcome()

# Menu Handler
def handleMainMenu():
    """
    Handles the main menu and interprets user input.

    1 = Buy a Ticket.
    2 = Scratch Ticket.
    3 = View Inventory.
    4 = View Stats.
    5 = Log Out.
    6 = Quit.
    """
    user_input = int(input("Choose an option from above: "))

    while user_input < 1 or user_input > 6:
        user_input = int(input("Invalid Choice, Try Agaon: "))

    match user_input:
        case 1: buy_ticket()
        case 2: scratch_ticket()
        case 3: view_inventory()
        case 4: view_stats()
        case 5: logout()
        case 6: exit(1)

def mainMenu():
    """Prints the main menu and calls the handling function."""
    clear_console()

    print(f"Welcome, {activeUser.username}")
    print(f"Current Bal: ${activeUser.balance:.2f}")
    print("\t[1]: Buy Tickets")
    print("\t[2]: Scratch Ticket")
    print("\t[3]: View Inventory")
    print("\t[4]: View Stats")
    print("\t[5]: Log out")
    print("\t[6]: Exit")

    handleMainMenu()

def handleWelcome():
    """
    Handles the Welcome screen and interprets user input.

    1 = Login
    2 = Signup
    3 = Quit
    """
    user_input = int(input("Please choose an option from above: "))

    while user_input < 1 or user_input > 3:
        user_input = int(input("Invalid Choice, Try again: "))

    match user_input:
        case 1:
            login()
        case 2:
            signup()
        case 3:
            exit(1)

def welcome(showLogin: bool = True):
    """
    Welcomes the user:
    If there are no users in the database then we redirect to signup.
    If there are users in the database then we show the welcome page.

    :param showLogin: Whether to show the login option. (default: True)
    :type showLogin: bool, optional
    """
    global dataHandler

    print(f"{Fore.GREEN}._- Welcome to "
          f"{Fore.RED}S{Fore.YELLOW}c{Fore.GREEN}r{Fore.BLUE}a{Fore.CYAN}t{Fore.MAGENTA}c{Fore.WHITE}h{Fore.GREEN}"
          f" Tickets -_.{Fore.RESET}")

    if not showLogin:
        print("There are no users in the database, please create one!")
        signup()
    else:
        print("Please choose an option: ")
        print("\t[1]: Login")
        print("\t[2]: Signup")
        print("\t[3]: Exit")
        handleWelcome()

    mainMenu()

def main():
    """
    Main function of the program.

    Creates a new instance of DataHandler and loads the data.
    Creates a new instance of TicketHandler.

    If there are no users then we call welcome with False.
    If there are users then we call welcome.
    """
    global dataHandler, tickerHandler

    dataHandler = DataHandler()
    dataHandler.read_data()
    if dataHandler is None:
        print(Fore.RED + "Database not loaded")
        exit(1)

    tickerHandler = TicketHandler(dataHandler)

    if len(dataHandler.users) <= 0:
        welcome(False)
    else:
        welcome()
if __name__ == '__main__': main()