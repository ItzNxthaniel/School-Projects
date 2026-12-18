# Nathaniel C. Moratto
# May 7th, 2025
# Final Project - Main

# Imports
from handlers.DataHandler import DataHandler
from handlers.CryptoHandler import CryptoHandler
import re

# Classes
dataHandler = None
cryptoHandler = None

# State
state_username = None
state_password = None

# Log the user into the program.
def login(username = None, password = None):
    # Yet again, PyCharm...
    global state_username, state_password

    # If the User is None and Password is none, ask for them and check the regex.
    if username is None and password is None:
        print("Please login to continue.")
        username = input("\tUsername: ")
        while not re.match("^[a-zA-Z0-9_-]{5,32}$", username):
            username = input("\tUsername didn't match requirements, try again: ")

        password = input("\tPassword: ")
        while not re.match("^(?=.*[a-z])(?=.*[A-Z])(?=.*\\d)(?=.*[!@#$%^&*()_+])[a-zA-Z0-9!@#$%^&*()_+]{8,}$",
                           password):
            password = input("\tPassword didn't match requirements, try again: ")

    # Loop to keep asking for login if it's incorrect.
    # Hash the password so we can check their secure password.
    while dataHandler.logins_dict.get(username) != cryptoHandler.hash_password(password):
        print("Incorrect username or password. Please try again.")
        username = input("\tUsername: ")
        while not re.match("^[a-zA-Z0-9_-]{5,32}$", username):
            username = input("\tUsername didn't match requirements, try again: ")

        password = input("\tPassword: ")
        while not re.match("^(?=.*[a-z])(?=.*[A-Z])(?=.*\\d)(?=.*[!@#$%^&*()_+])[a-zA-Z0-9!@#$%^&*()_+]{8,}$",
                           password):
            password = input("\tPassword didn't match requirements, try again: ")

    # Set a state username and state password.
    state_username = username
    state_password = password

# Sign the user up
def signup():
    # PyCharm...
    global state_username, state_password

    # Ask for username and password, and keep asking until they match the regex and if the username doesn't exist.
    print("\nPlease sign up to continue.")
    username = input("\tUsername: ")
    while not re.match("^[a-zA-Z0-9_-]{5,32}$", username) and dataHandler.logins_dict.get(username) is not None:
        username = input("\tUsername didn't match requirements or is already taken, try again: ")

    password = input("\tPassword: ")
    while not re.match("^(?=.*[a-z])(?=.*[A-Z])(?=.*\\d)(?=.*[!@#$%^&*()_+])[a-zA-Z0-9!@#$%^&*()_+]{8,}$",
                       password):
        password = input("\tPassword didn't match requirements, try again: ")

    # Push a new entry into the logins dictionary and save it, using the hashed password so we can safe it securely.
    dataHandler.logins_dict.update({username: cryptoHandler.hash_password(password)})
    dataHandler.save_logins()

    # Set a state username and state password.
    state_username = username
    state_password = password

# Show accounts, and whether we show the choice option.
def showAccounts(promptChoice = True):
    # If the user accounts are empty, then we go say there is no accounts.
    if len(dataHandler.accounts_list) <= 0:
        print("There are no accounts in the database.")
        mainMenu()
        return

    # Print accounts title and the format.
    print("\nAccounts: (Name: Username)")

    """
    Iterate through each account, and set a variable for ease-of-use.
    Prompt the user with the account information.
    """
    for i in range(0, len(dataHandler.accounts_list)):
        account = dataHandler.accounts_list[i]

        print(f"\t[{i + 1}]: {account['name']} ({account['username']})")

    # If prompt choice is set continue.
    if promptChoice:
        # Do they want to choose an account and show the password?
        print("\nChoose an account to view password (0 to return to main menu): ")
        user_choice = int(input("Please choose an account: "))
        if user_choice == 0:
            mainMenu()
            return

        # Keep looping until we get a valid coice.
        while user_choice < 0 or user_choice > len(dataHandler.accounts_list) + 1:
            user_choice = int(input("Invalid choice, try again: "))

        # Set their choice to 1 less for index reasons.
        account_choice = user_choice - 1

        # Set account variable for ease-of-use.
        account = dataHandler.accounts_list[account_choice]
        # Print the password.
        print(f"\nPassword for {account['name']} ({account['username']}) is: {cryptoHandler.decrypt_password(account['password'])}")

        # Ask if the user would like to modify the account.
        user_choice = input("\nWould you like to modify this account? (y/n): ").lower()
        while user_choice != "y" and user_choice != "n":
            user_choice = input("Invalid choice, try again: ").lower()

        # If the user chooses y, call modifyAccounts with their choice.
        # Else, go back to the main menu.
        if user_choice == "y":
            modifyAccounts(account_choice)
        else:
            mainMenu()

    return

# Add account functionality
# Asks the user for name, username, and password.
def addAccount():
    print("\nPlease enter the following information to add an account:")
    name = input("\tName: ")
    username = input("\tUsername: ")
    password = input("\tPassword: ")

    # Once we have all the details, we add an account to the list, and encrypt the password.
    dataHandler.accounts_list.append({
        "name": name,
        "username": username,
        "password": cryptoHandler.encrypt_password(password)
    })
    # Save the accounts file with the updated account.
    dataHandler.save_accounts(state_username)

    # Redirect the user to modify accounts menu.
    modifyAccounts()
    return

# Removes the user's account information.
def removeAccount(account = None):
    # If the user accounts are empty, then we go say there is no accounts.
    if len(dataHandler.accounts_list) <= 0:
        print("There are no accounts in the database.")
        mainMenu()
        return

    # If the account parameter is None, we prompt the user to choose an account.
    if account is None:
        print("\nPlease choose an account to remove:")
        showAccounts(False)
        user_choice = int(input("Please choose an account (Choose 0 to return to main menu): "))
        if user_choice == 0:
            mainMenu()
            return

        while user_choice < 1 or user_choice > len(dataHandler.accounts_list):
            user_choice = int(input("Invalid choice, try again: "))

        account = user_choice - 1

    # Set remove account to what we delete so we can return an answer to the user.
    removedAccount = dataHandler.accounts_list.pop(account)

    # Save the accounts file after we have removed the account.
    dataHandler.save_accounts(state_username)
    print(f"\nYou have removed {removedAccount['name']} ({removedAccount['username']}) from your account list.")

    # Redirect to MainMenu.
    mainMenu()
    return

# Edit the user's account information.
def editAccount(account = None):
    # If the user accounts are empty, then we go say there is no accounts.
    if len(dataHandler.accounts_list) <= 0:
        print("There are no accounts in the database.")
        mainMenu()
        return

    # If the account parameter is None, we prompt the user to choose an account.
    if account is None:
        print("\nPlease choose an account to edit:")
        # Bypass the choice option on showAccounts
        showAccounts(False)
        user_choice = int(input("Please choose an account (Choose 0 to return to main menu): "))
        if user_choice == 0:
            mainMenu()
            return

        while user_choice < 1 or user_choice > len(dataHandler.accounts_list):
            user_choice = int(input("Invalid choice, try again: "))

        account = user_choice - 1

    # Set selectedAccount for ease-of-use.
    selectedAccount = dataHandler.accounts_list[account]

    # Show the user what account they choose, and ask the user what action they would like to do.
    print("\nYou've chosen to edit " + selectedAccount['name'] + " (" + selectedAccount['username'] + ").")
    print("\t[1]: Change Name")
    print("\t[2]: Change Username")
    print("\t[3]: Change Password")
    print("\t[4]: Return to Edit Accounts Menu")
    user_choice = int(input("Please choose an option: "))
    while user_choice < 1 or user_choice > 4:
        user_choice = int(input("Invalid choice, try again: "))

    """
    Handle the user's choice.
    
    1: Change Name
    2: Change Username
    3: Change Password
    4: Return to Edit Accounts Menu
    """
    if user_choice == 1:
        selectedAccount['name'] = input("\tNew Name: ")
    elif user_choice == 2:
        selectedAccount['username'] = input("\tNew Username: ")
    elif user_choice == 3:
        selectedAccount['password'] = cryptoHandler.encrypt_password(input("\tNew Password: "))
    else:
        modifyAccounts()

    print("You have successfully edited " + selectedAccount['name'] + " (" + selectedAccount['username'] + ").")
    dataHandler.save_accounts(state_username)
    mainMenu()
    return

"""
Handles the modify accounts menu, calls functions based on user choice.
Also pass account variable with default None so we can handle modification from View Accounts.

1: Add Account
2: Remove Account
3: Edit Account
4: Return to Main Menu
Any other value is invalid, and we reask user.
"""
def handleModifyAccounts(user_choice, account = None):
    match user_choice:
        case 1:
            addAccount()
        case 2:
            removeAccount(account)
        case 3:
            editAccount(account)
        case 4:
            mainMenu()
            return
        case _:
            handleModifyAccounts(int(input("Invalid choice, try again: ")), account)

# Modify account menu, present the user with options to modify different accounts.
# Also pass account variable with default None so we can handle modification from View Accounts.
def modifyAccounts(account = None):
    print("\nPlease choose an option below to edit accounts:")
    print("\t[1]: Add Account")
    print("\t[2]: Remove Account")
    print("\t[3]: Edit Account")
    print("\t[4]: Return to Main Menu")
    handleModifyAccounts(int(input("Please choose an option: ")), account)

"""
Handles the main menu, calls functions based on user choice.

1: View Accounts
2: Modify Account
3: Exit
Any other value is invalid, and we reask user.
"""
def handleMainMenu(user_choice):
    match user_choice:
        case 1:
            showAccounts()
        case 2:
            modifyAccounts()
        case 3:
            exit()
        case _:
            handleMainMenu(int(input("Invalid choice, try again: ")))

def mainMenu():
    # Yet again pycharm yelling at me.
    global state_username, state_password

    # Safety check for valid use login.
    if state_username is None or state_password is None:
        welcome()
        return

    # Once we have the user's password we load the fernet with that username.
    cryptoHandler.setup_fernet(state_password)

    # Once we have the user's username we load all accounts into the memory for that user.
    dataHandler.read_accounts(state_username)
    print("\nWelcome back, " + state_username + "!")
    print("\t[1]: View Accounts")
    print("\t[2]: Modify Account")
    print("\t[3]: Exit")
    handleMainMenu(int(input("Please choose an option from above: ")))

"""
Handles the welcome screen, calls functions based on user choice.

1: Login
2: Signup
3: Exit
Any other value is invalid, and we reask user.
"""
def handleWelcome(user_choice):
    match user_choice:
        case 1:
            login()
        case 2:
            signup()
        case 3:
            exit()
        case _:
            handleWelcome(int(input("Invalid choice, try again: ")))

def welcome(showLogin = True):
    print("Welcome to CryptoVault!")

    """
    If check for different menu states based on if there are logins or not.
    """
    if not showLogin:
        print("There are no logins in the database. Redirecting to signup.")
        signup()
    else:
        print("Please choose an option: ")
        print("\t[1]: Login")
        print("\t[2]: Signup")
        print("\t[3]: Exit")
        handleWelcome(int(input("Please choose an option from above: ")))

    # Direct to the main menu once logged in.
    mainMenu()

# Wrap for Main
def main():
    # Access globally defined variables
    # Did this so PyCharm will stop yelling at me.
    global dataHandler, cryptoHandler

    # Initialize a new CryptoHandler
    cryptoHandler = CryptoHandler()

    # Initialize a new Datahandler
    dataHandler = DataHandler()

    # Read the login data.
    dataHandler.read_data()

    # If the logins file is empty, we will switch the user to welcome and prompt for signup otherwise,
    # redirect the user to full welcome screen.
    if len(dataHandler.logins_dict) <= 0:
        welcome(False)
    else:
        welcome()

if __name__ == "__main__":
    main()