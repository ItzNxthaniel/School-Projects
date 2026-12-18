# Nathaniel C. Moratto
# May 7th, 2025
# Final Project - DataHandler Class

# Imports
"""
Imports

AST is a library that helps process text into Python objects.
Pathlib is a library that helps with file operations.
"""
import ast
from pathlib import Path

# Logins and Accounts file paths
logins_file = Path("../data/logins.json")
account_file = Path("../data/accounts.json")

"""
    Class for handling data operations.
    
    Helper functions wrapped into a class for ease of use, and cleanup the main file.
"""
class DataHandler:
    def __init__(self):
        # Store the login dict in the class.
        self.logins_dict = None
        # Store the user's accounts in the class.
        self.accounts_list = None

        # Uses pathlib to check if the files exist.
        if not logins_file.exists():
            logins_file.touch()
            logins_file.write_text("{}")

        # Uses athlib to check if the files exist.
        if not account_file.exists():
            account_file.touch()
            account_file.write_text("{}")

    """
    The following comments go for both read_data and read_accounts.
    """
    def read_data(self):
        logins_text = logins_file.read_text().strip()

        try:
            # Uses AST to read the login file text and evaluate it into a dictionary.
            self.logins_dict = ast.literal_eval(logins_text)

            # Raise an error if the logins file is not a dictionary.
            if not isinstance(self.logins_dict, dict):
                raise ValueError("The logins file is not formatted correctly.")
        except Exception as e:
            # If it errors, print the error and set logins dictionary to an empty dictonary.
            print("Error reading logins file: ", e)
            self.logins_dict = {}

    def read_accounts(self, username):
        try:
            accounts_text = account_file.read_text().strip()
            full_accounts = ast.literal_eval(accounts_text)

            if not isinstance(full_accounts, dict):
                raise ValueError("The accounts file is not formatted correctly.")

            if username not in full_accounts:
                full_accounts[username] = []

            self.accounts_list = full_accounts[username]
            self.save_full_accounts(full_accounts)
        except Exception as e:
            print("Error reading accounts file: ", e)
            self.accounts_list = []

    # Save the logins file to disk.
    def save_logins(self):
        logins_file.write_text(str(self.logins_dict))

    # Prepares the users accounts into the full accounts dictionary and save it.
    def save_accounts(self, username):
        try:
            # Read the full accounts file.
            accounts_text = account_file.read_text().strip()
            # Uses AST to eval into a python dictionary.
            full_accounts = ast.literal_eval(accounts_text)

            # Raise error if the accounts file is not a dictionary.
            if not isinstance(full_accounts, dict):
                raise ValueError("The accounts file is not formatted correctly.")

            # Updates the users local account to the updated state.
            full_accounts[username] = self.accounts_list
            # Run save full accounts.
            self.save_full_accounts(full_accounts)
        except Exception as e:
            print("Error saving accounts file: ", e)

    # Saves the full account list to disk.
    def save_full_accounts(self, full_accounts):
        account_file.write_text(str(full_accounts))