# Nathaniel C. Moratto
# 10.21.2024
# Craps! Game

import random

# Create the initial choice.
player = {"name": "", "cash": 0}

# Variable to help with breaking out of loops.
playAgain = True
firstGame = True

# Welcome the user and explain the rules
print("Welcome to Craps! A dice betting game! Place a bid, and you win or lose depending on these rules:")
print("If on your first initial roll you get a:")
print("\t 7 or 11, you immediately win.")
print("\t 2, 3, or 12, you immediately lose.")
print("If you make it past your initial roll, your roll amount will become your point.")
print("When you roll again if you get:")
print("\tA roll that equals your point, you win.")
print("\tA 7, you lose.")
print("If you don't get your point or a 7, the game repeats again, and you point becomes your new roll.")

print("\nLet's... Get... Started!!!")

# Get a name for personalization!
player["name"] = input("Please enter your name: ")

# Default user choice and a while loop to make sure users choice is within constraints
choice = 0
while choice < 1 or choice > 2:
    # If the user wants to play again and this is not their first game, skip the main menu.
    if playAgain and not firstGame:
        choice = 1
    else:
        # If this is the user's first game, deem it a new game and turn firstGame to false.
        firstGame = False

        # Show the main menu.
        print("Please pick a valid option from the menu below, you just have to type the number associated:")
        print("\t1. Play Game.")
        print("\t2. Quit Game.")
        choice = int(input("Make your selection: "))

    # Skip the iteration if the user chooses a number other than 1 or 2.
    if choice != 1 and choice != 2:
        firstGame = True
        continue

    # If the choice is 1, then we're playing the game.
    if choice == 1:
        # While playAgain is True
        while playAgain:
            # If the player has 0 cash, then ask them what they want their starting bankroll to be.
            if player["cash"] == 0:
                player["cash"] = int(input(f"\nAlright {player['name']}, please enter your starting bankroll amount: $"))

            # Default playAgain to false
            playAgain = False
            print("\nLet's get this game going!")

            # Ask the user for their best.
            bet = int(input("Please enter your bet: $"))
            # Keep looping if their bet is more than their amount or less than 1.
            while bet > player["cash"] or bet < 1:
                print(f"\nYour bet must be greater than $0 and less than ${player["cash"] + 1}")
                bet = int(input("Please enter your bet: $"))

            # Roll the first dice and pause for an input, calculate the first roll, and print the first roll amount.
            input("\nPress enter to roll your first dice...")
            roll1 = random.randint(1, 6)
            print(f"\tYour first dice is {roll1}")

            # Roll the second dice and pause for an input, calculate the second roll, and print the second roll amount.
            input("\nPress enter to roll your second dice...")
            roll2 = random.randint(1, 6)
            print(f"\tYour second dice is {roll2}")

            # Calculate the point and print the point.
            point = roll1 + roll2
            print(f"\nYour rolled score is {point}")

            # If they initially rolled a 7 or 11, then they won.
            if point == 7 or point == 11:
                print("You won!")
                player["cash"] += bet
                print(f"You now have ${player['cash']}")
            # If they initially rolled a 2, 3, or 12, then they lost.
            elif point == 2 or point == 3 or point == 12:
                print("You lost!")
                player["cash"] -= bet
                if player["cash"] <= 0:
                    player["cash"] = 0
                else:
                    print(f"You now have ${player['cash']}")
            # Start the loop for rolling while they have cash and the point doesn't equal 7.
            else:
                while point != 7 and player["cash"] > 0:
                    print("No decision... Rolling again")

                    # Same logic for rolling as above.
                    input("\nPress enter to roll your first dice...")
                    roll1 = random.randint(1, 6)
                    print(f"\tYour first dice is {roll1}")
                    input("\nPress enter to roll your second dice...")
                    roll2 = random.randint(1, 6)
                    print(f"\tYour second dice is {roll2}")

                    # Calculate the new score.
                    score = roll1 + roll2
                    print(f"\nYour rolled score is {score}")

                    # If the score equals the point, then they won.
                    if score == point:
                        print("You won!")
                        player["cash"] += bet
                        print(f"You now have ${player['cash']}")

                        break
                    # If they rolled a 7 they lost.
                    elif score == 7:
                        print("You lost!")
                        player["cash"] -= bet
                        if player["cash"] <= 0:
                            player["cash"] = 0
                        else:
                            print(f"You now have ${player['cash']}")

                        break
                    # If they're save, then set the point to the new score.
                    else:
                        point = score

            # Set playAgain to true, and check the cash. If they are at 0, tell them they ran out of money, and break the loop.
            playAgain = True
            if player["cash"] == 0:
                print("You have ran out of money! Better luck next time!")
                choice = 0
                firstGame = True
                break

            # If they won, ask the game if they want to play again. If yes, then setup play again. If not, then break to the menu.
            playAgainChoice = 0
            while playAgainChoice < 1 or playAgainChoice > 2:
                print("\nDo you want to play again? Choose an option from the menu below: ")
                print("\t1. Yes")
                print("\t2. No")
                playAgainChoice = int(input("Make your selection: "))

                if playAgainChoice == 1:
                    break

                if playAgainChoice == 2:
                    choice = 0
                    firstGame = True

                playAgainChoice = 0
                break

            if firstGame:
                break
    else:
        print("Thank you for playing!")