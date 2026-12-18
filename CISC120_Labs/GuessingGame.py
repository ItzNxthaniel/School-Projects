# Nathaniel C. Moratto
# 09.09.24
# Guessing Game (w/ Winning & Losing)

import random
import json
from pathlib import Path

# Some default values like the path to the database, what the default user data should be, and the empty data object.
dbLocation = "../Data/numberGamblingDatabase.json"
defaultUser = {
    "cash": 1000,
    "wins": 0,
    "losses": 0,
    "highestBet": 0,
    "lowestBet": 0,
    "highRange": 10,
}
data = {}

# Database functions:
# Loads the database. Checks if it exists, if it doesn't create a new file. If it does load it into `data`
def loadDatabase():
    dbFilePath = Path(dbLocation)
    if not dbFilePath.exists():
        dbFile = open(dbLocation, "x")
        json.dump({}, dbFile, indent=4)
        return {}
    else:
        dbFile = open(dbLocation, "r")
        return json.load(dbFile)

# Saves the database. Either use the `data` object by default or use the object passed into the function.
def saveDatabase(newData = data):
    dbFile = open(dbLocation, "w")
    json.dump(newData, dbFile, indent=4)

# Saves the user's data. THis updates the user's item with their new data, and then saves the database.
def saveUserData(userData, username):
    data[username] = userData

    saveDatabase(data.copy())

# Creates a new user from a given username or asks for one. Checks for already existing username.
def createUser(username = None):
    if not username:
        username = input("\nTo create a new user, enter the username: ")

    while data.get(username):
        username = input("\nSorry, that username is already taken. Please choose a different one: ")

    if username == "EXIT":
        welcomeMenu()
        return ""

    newUser = {key: default for key, default in defaultUser.items()}
    data[username] = newUser

    saveDatabase(data.copy())
    return username

# Deletes a user from the database, either deletes completely (Severity = 0) or resets their stats to default (Severity = 1)
def delUser(severity, username):
    if not data.get(username):
        print("No user exists with that username")
        return False

    data.pop(username)
    if severity == 0:
        saveDatabase(data.copy())
    if severity == 1:
        createUser(username)

    return True

# Completely wipes the database if confirmation was given.
def wipeDatabase(confirmDeletion):
    if confirmDeletion:
        saveDatabase({})

        print("The database has been wiped.")
        handleWelcomeMenu()
    else:
        print("Action avoided")
        handleWelcomeMenu()

# Game Functions
# Saves the database and ends the program.
def exitGame():
    saveDatabase(data.copy())
    exit()

# Gets the user WL Ratio, if the user has 0 losses, then their WL Ratio is their wins.
# Otherwise, divide wins / losses
def getWLRatio(userData):
    if userData["losses"] == 0:
        return float(userData["wins"])

    return userData["wins"] / userData["losses"]

# Prints the user's stats to them
def viewStats(username):
    userData = data.get(username)

    print(f"\nStats for {username}")
    print(f"Balance: ${userData["cash"]}")
    print(f"Wins/Losses: {userData["wins"]}/{userData["losses"]}")
    print(f"WL Ratio: {getWLRatio(userData)}")
    print(f"Largest Bet: {userData["highestBet"]}")
    print(f"Lowest Bet: {userData["lowestBet"]}")
    handleLoginMenu(username)

# Handle the user's guess
def handleGuess(userData, bet, randomNumber, guessedNumber):
    # Check to see if this is their highest bet and set it in the userdata if it is.
    if bet > userData["highestBet"]:
        userData["highestBet"] = bet

    # Check to see if the lowestBet is 0 or if this is their lowest bet and set it in the userdata if it is.
    if userData["lowestBet"] == 0 or bet < userData["lowestBet"]:
        userData["lowestBet"] = bet

    # If the user guessed the number correctly, update their wins and cash.
    if guessedNumber == randomNumber:
        userData["cash"] += bet * 2
        userData["wins"] += 1

        print(f"Nice job! You got it right. You now have ${userData["cash"]}")

    # If the user was one away, tease them a little bit... But still take their money and add a loss.
    elif (guessedNumber + 1) == randomNumber or (guessedNumber - 1) == randomNumber:
        userData["cash"] -= bet
        userData["losses"] += 1

        print(f"Ah! You were one away. The number was {randomNumber}. You now have ${userData["cash"]}")

    # Finally if the user did not get it right, remove the bet from their cash, and add a loss.
    else:
        userData["cash"] -= bet
        userData["losses"] += 1

        print(f"I'm sorry that is not correct. The number was {randomNumber}. You now have ${userData["cash"]}")

# Continuous Gamble, keep gambling unless told to EXIT
def continousGamble(userData, username):
    # Welcome the user, told them the winnings, and how much cash they have. Then ask for a bet.
    print("\nWelcome to continuous gambling! Where you can let your gambling addiction go wild!")
    print("If you win you get 2x your bet, if you lose you lose your bet.")
    bet = int(input(f"You currently have ${userData["cash"]}, how much would you like to bet: "))

    # Keep asking for a bet if they don't have enough cash or the bet is a less or equal to 0.
    while userData["cash"] < bet or bet <= 0:
        bet = int(input(f"You do not have enough cash to bet ${bet}, Try again: "))

    # Print the bet amount and alert the player they may leave at any point.
    print(f"Alright! ${bet} is on the table. Let's get this party started!")
    print("If at anytime you want to end, type in EXIT, instead of a number. Your bet will not be lost for that play.")

    # Begin the loop, while the user has enough cash.
    while userData["cash"] >= bet:
        # Generate the random number between 1 and the users desired high range.
        randomNumber = random.randint(1, userData["highRange"])

        # Prompt for the number.
        guessedNumber = input(f"\n(${userData["cash"]}) The range is between 1-{userData["highRange"]}, please guess a number: ")

        # Handle the exit command
        if guessedNumber.upper() == "EXIT":
            saveUserData(userData, username)
            gambleMenu(username)
            return

        # Handle the user's guess
        else:
            handleGuess(userData, bet, randomNumber, int(guessedNumber))

    # Code to run if the while loop ends. Tell the user they don't have anymore money. Save the data, and head back to gamble me
    print(f"You don't have enough cash to bet ${bet} anymore")
    saveUserData(userData, username)
    gambleMenu(username)

# Single gamble! Only bet once and guess once.
def singleGamble(userData, username):
    # Welcome the user, tell them the winnings, and their current cash. Then ask how much they want to bet.
    print("\nWelcome to a single gamble!")
    print("If you win you get 2x your bet, if you lose you lose your bet.")
    bet = int(input(f"You currently have ${userData["cash"]}, how much would you like to bet? "))

    # Keep asking for a bet if they don't have enough cash or the bet is not more than 0.
    while userData["cash"] < bet or bet <= 0:
        bet = int(input(f"You do not have enough cash to bet ${bet}, Try again: "))

    # Tell them the confirmed bet, and alert them of the exit command.
    print(f"Alright! ${bet} is on the table. Let's get this party started!")
    print("If at anytime you want to end, type in EXIT, instead of a number. Your bet will not be lost for that play.")

    # Generate the random number between 1 and the user's high range.
    randomNumber = random.randint(1, userData["highRange"])

    # Prompt the user to guess the number.
    guessedNumber = input(f"\n(${userData["cash"]}) The range is between 1-{userData["highRange"]}, please guess a number: ")

    # If the user does not prompt EXIT, then handle the user's guess.
    if guessedNumber.upper() != "EXIT":
        handleGuess(userData, bet, randomNumber, int(guessedNumber))

    # Save the userdata and return to the gambling menu.
    saveUserData(userData, username)
    gambleMenu(username)

# Change the user's highest range.
def changeRange(userData, username):
    # Prompt for their desired high range
    desiredHighRange = input(f"Current range is 1-{userData["highRange"]} Please enter your new high range: ")

    # Keep asking if their desired high range is less than 5.
    while int(desiredHighRange) < 5:
        desiredHighRange = input("Your highest range must at least be 5, please enter a new number: ")

    # Set the user's high range
    userData["highRange"] = int(desiredHighRange)

    # Confirm the new range, save the data, and return to the gambling menu.
    print(f"Range is now 1-{userData["highRange"]}")
    saveUserData(userData, username)
    gambleMenu(username)

# Handle the gamble menu input and call the right function.
def handleGambleMenu(userData, username):
    desiredAction = int(input("To choose an option, type in the number: "))
    if desiredAction == 1:
        continousGamble(userData, username)
    elif desiredAction == 2:
        singleGamble(userData, username)
    elif desiredAction == 3:
        changeRange(userData, username)
    elif desiredAction == 4:
        loginMenu(username)

# The Gambling Menu. Print to the user all their possible options.
def gambleMenu(username):
    userData = data.get(username)
    print(f"\nIt's time to gamble! Your current range is (1 - {userData["highRange"]}) These are the following options:")
    print("[1]: Continuous Gamble, keep gambling on a specific bet you start with.")
    print("[2]: Single Gamble, one-time gamble!")
    print("[3]: Change range.")
    print("[4]: Back to Main Menu.")
    handleGambleMenu(userData, username)

# Handle the login menu and call the right function.
def handleLoginMenu(username):
    desiredAction = int(input("To choose an option, type in the number: "))
    if desiredAction == 1:
        gambleMenu(username)
        return
    elif desiredAction == 2:
        viewStats(username)
    elif desiredAction == 3:
        if delUser(1, username):
            print("Data has been wiped.")
            handleLoginMenu(username)
    elif desiredAction == 4:
        welcomeMenu()
    elif desiredAction == 5:
        exitGame()

# The Login Menu. Print to the user all their possible options.
def loginMenu(username):
   print(f"\nWelcome {username}, these are the following options:")
   print("[1]: Gamble")
   print("[2]: View Stats")
   print("[3]: Wipe Data")
   print("[4]: Logout")
   print("[5]: Exit Game")
   handleLoginMenu(username)

# Login the user
def login(username = None):
    # If there was no username passed, ask for the username.
    if not username:
        username = input("Please input your username: ")

    # Keep looping if no username was given or if the username already exists.
    # If the username is EXIT it will exit the prompt.
    while not username or not data.get(username):
        if username == "EXIT":
            welcomeMenu()
            return

        username = input("No user found with that username, please try again: ")

    # Show the login menu!
    loginMenu(username)

# Handle the welcome menu and call the right function.
def handleWelcomeMenu():
    desiredAction = int(input("To choose an option, type in the number: "))
    if desiredAction == 1:
        login()
    elif desiredAction == 2:
        username = createUser()
        login(username)
    elif desiredAction == 3:
        if delUser(0, input("\nPlease enter the username of the user wou would like to delete: ")):
            print("User has been deleted.")

        handleWelcomeMenu()
    elif desiredAction == 4:
        wipeDatabase(bool(input("Are you sure you want to wipe the database. This action is not undoable (True/False): ").title()))
    elif desiredAction == 5:
        exitGame()

# The Welcome Menu. Print to the user all their possible options.
def welcomeMenu():
    print("\nWelcome! These are the following options:")
    print("[1]: Login")
    print("[2]: New User")
    print("[3]: Delete User")
    print("[4]: Wipe Database")
    print("[5]: Exit Game")
    handleWelcomeMenu()

# Welcome the user, let them know the database needs to load.
print("Welcome to the ULTIMATE number guessing gambling game!")
print("Please give the system a moment to fetch the database...")
# Set the data to the load database.
data = loadDatabase()

# Show the welcome menu.
welcomeMenu()