# Nathaniel C. Moratto
# 09.30.24
# Dice Game
import random

playerData = {}

# Welcome the user and explain the rules.
print("Welcome to the Dice Game!")
print("Each player will roll 2 dice, 3 times. At the end each player will get told their scores for each roll, their total score (each score added up), and your average score.")
print("The player with the highest score wins!\n")

# Ask how many players are participating.
playerCount = int(input("How many players are participating: "))

# Keep asking for how many players if they enter anything less than 2.
while playerCount < 2:
    print("There must be at least 2 players.")
    playerCount = int(input("Please enter a new number of players: "))

# Initialize the data based on how many players.
for i in range(1, playerCount + 1):
    playerData[f"Player {i}"] = {
        "scores": [],
        "total": -1
    }

"""
Loop through the player data and let each player roll 3 times. Saving a roll each time.
After the player rolls 3 times, add the total to their data.
"""
for player, data in playerData.items():
    print(f"\nAlright {player},  your turn!")

    for i in range(1, 4):
        input("Press ENTER to roll the dice.")
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        rollScore = dice1 + dice2
        print(f"You rolled: {rollScore}")

        data['scores'].append(rollScore)

    data['total'] = sum(data['scores'])
    print(f"You total score is: {data['total']}")


# Variables for Largest and Lowest player
largestPlayer = ""
largest = -1
lowestPlayer = ""
lowest = 999

# Loop through each player, and tell them their results. Along with handling largest and lowest.
for player, data in playerData.items():
    print(f"\n{player}'s Data:")
    print(f"\tScores: {data['scores']}")
    print(f"\tTotal: {data['total']}")
    print(f"\tAverage: {data['total'] // len(data['scores'])}")

    if data['total'] > largest:
        largestPlayer = player
        largest = data['total']

    if data['total'] < lowest:
        lowestPlayer = player
        lowest = data['total']

# Print the largest player and their score and lowest player and their score.
print(f"\n{largestPlayer} has the highest score with {largest} points.")
print(f"{lowestPlayer} has the lowest score with {lowest} points.")

# Finally print the winner!
print(f"{largestPlayer} wins!")