# Nathaniel C. Moratto
# 12.5.24
# RPG Game (Final Project)

# Imports
import random

from Avatar import Avatar
from Enemy import Enemy
from Chest import Chest

# Variables
encounters = []
keepPlaying = True
firstRoom = True

# Functions
# Setup function to get name, class type, weapon, and difficulty.
def setupAvatar():
    # Ask the name of the avatar.
    avatarName = input("Firstly, set a name for your avatar: ")
    print("\nClass Types:")
    print("\t1. Mage (Magic Power, Distance Fighting)")
    print("\t2. Barbarian (Heavy, Slow, Two-Handed Fighting)")
    print("\t3. Rogue (Fast, Light Damage, Knives)")

    # Ask the class type.
    classChoice = int(input("Choose a class type from above (1-3): "))
    while classChoice < 1 or classChoice > 3:
        classChoice = int(input("Invalid choice. Please between a number from 1-3: "))

    # Determine class.
    if classChoice == 1:
        classType = "Mage"
    elif classChoice == 2:
        classType = "Barbarian"
    else:
        classType = "Rogue"

    # Setup possible weapons based on class.
    weapons = []
    if classChoice == 1:
        weapons = ["Staff", "Wand"]
    elif classChoice == 2:
        weapons = ["Axe", "Sword", "Mace"]
    else:
        weapons = ["Single-Knife", "Daggers", "Throwing Knives"]

    # Ask weapon choices.
    print("\nWeapon Choices:")
    for i in range(0, len(weapons)):
        print(f"{i + 1}. {weapons[i]}")

    weaponChoice = int(input(f"Choose a weapon from above 1-{len(weapons)}: "))
    while weaponChoice < 1 or weaponChoice > len(weapons):
        weaponChoice = int(input("Invalid choice. Please choose again: "))

    # Setup chosen weapon.
    chosenWeapon = weapons[weaponChoice - 1]

    # Ask game difficulty.
    print("Game Difficulty: ")
    print("\t1. Easy (More Health, More Damage)")
    print("\t2. Medium (Medium Health, Medium Damage)")
    print("\t3. Hard (Low Health, Low Damage")
    difficultyChoice = int(input("Please choose a difficulty from above (1-3): "))

    while difficultyChoice < 1 or difficultyChoice > 3:
        difficultyChoice = int(input("Invalid choice. Please choose again (1-3): "))

    # Setup health, damage, and strength based on game difficulty.
    health = 0
    damage = 0
    strength = 1.0
    if difficultyChoice == 1:
        health = 250
        damage = 10
        strength = 1.8
    elif difficultyChoice == 2:
        health = 225
        damage = 5
        strength = 1.4
    else:
        health = 200
        damage = 3
        strength = 1.0

    # Return avatar object.
    return Avatar(avatarName, health, damage, strength, classType, chosenWeapon)

# Generate a new encounter for the list.
def generateEncounter():
    encounter_decision = random.random()

    # If encounter is greater than or equal to 0.8, generate a loot room.
    # If encounter is less than 0.8, generate an enemy room.
    if encounter_decision >= 0.8:
        # Decide if loot is for health, damage, or strength
        loot_decision = random.randint(1, 3)
        if loot_decision == 1:
            loot = Chest("Health", random.randint(10, 25))
        elif loot_decision == 2:
            loot = Chest("Damage", random.randint(1, 5))
        elif loot_decision == 3:
            loot = Chest("Strength", random.uniform(0.1, 0.25))

        return loot
    else:
        return Enemy()

# Initial encounter population with 5 encounters in queue.
def populateEncounters():
    for num in range(0, 5):
        encounters.append(generateEncounter())

# Acquire item and change stat.
def acquireItem(avatar, item):
    if item.lootType == "Health":
        avatar.health += item.changeInPoints
        print(f"\tYou now have {avatar.health} health points.")
    elif item.lootType == "Damage":
        avatar.damage += item.changeInPoints
        print(f"\tYou now do {avatar.damage} damage points.")
    elif item.lootType == "Strength":
        avatar.strength += item.changeInPoints
        print(f"\tYou now have a {avatar.strength} strength multiplier.")

def fightAction(avatar, enemy):
    # Fight introduction
    print(f"\tBoth {avatar.name} and {enemy.name} square up and get ready to fight.")
    # First hit decider
    whoHits = random.randint(0, 1)

    # Fight loop
    while enemy.health > 0 or avatar.health > 0:
        # If whoHits is 0, avatar attacks
        if whoHits == 0:
            # Calculate the hit points and attack
            hitPoints = avatar.calculateDamage()
            input(f"\t{avatar.name} attacks... (press enter to continue)")
            print(f"\tand hits {enemy.name} for {hitPoints}")

            # Apply damage to enemy
            enemy.takeDamage(hitPoints)

            # Check if enemy is dead
            if enemy.health <= 0:
                print(f"\tYou have successfully killed {enemy.name}")
                avatar.addKills()
                break
            else:
                # State how much health the enemy has left
                print(f"\t{enemy.name} now has {enemy.health} health remaining.")

            # Flip whoHits so enemy attacks next
            whoHits = 1
        # If whoHits is 1, enemy attacks
        else:
            # Attack
            input(f"\t{enemy.name} attacks... (press enter to continue)")
            print(f"\tand hits {avatar.name} for {enemy.damage}")

            # Apply damage to avatar
            avatar.takeDamage(enemy.damage)
            if avatar.health <= 0:
                # If avatar is dead, break the loop
                break
            else:
                # State how much health the avatar has left.
                print(f"\t{avatar.name} now has {avatar.health} health remaining.")

            # Flip whoHits so avatar attacks next
            whoHits = 0

# Main Code
# Introduction to game
print("Welcome to Nathaniel's Super Cool RPG Game!")
print("In this game you will go through continuously \ngo through rooms until you decide to quit the game or die.")
print("You'll encounter chests that you can open, but be careful some might be rigged to kill you.")
print("You'll encounter different enemies that will try to make your adventure harder.")

# Cheeky yes or yes statement. They're forced to play the game.
print("\n\t 1. Yes")
print("\t 2. Yes")
beginChoice = int(input("Are you ready to begin (choose 1 or 2): "))

# While beginChoice check, making sure input is valid.
while beginChoice < 1 or beginChoice > 2:
    beginChoice = int(input("I'm sorry that's not a valid option. Choose again: "))

print("Excellent! Let's begin!")
# Call setup avatar and capture returned object.
playerAvatar = setupAvatar()

# State avatar and stats.
print("\nAlright your avatar is as follows:")
print(playerAvatar)

# Call populate encounters, queuing 5 encounters.
print("\nNow give me a moment to populate the encounters...")
populateEncounters()

# Gameplay begin.
print("\nLet's begin!")
while keepPlaying:
    # Add an encounter to the stats.
    playerAvatar.addEncounter()

    # If this is the first room, use a custom print statement, otherwise use a generic.
    if firstRoom:
        print("\nSlowly opening the door to the first room, you look inside and you find...")
        firstRoom = False
    else:
        print("\nYou proceed to the door to the next room. You slowly open it and you find...")

    # Declare encounters[0] to encounter for easier calling.
    encounter = encounters[0]

    # If it's a chest encounter print the appropriate statement and "acquire" the item.
    if encounter.getType() == "Chest":
        print("\tA Loot Room! Encountering a chest. You open the chest and discover a...")
        print(f"\t{encounter}")

        acquireItem(playerAvatar, encounter)
    # If it's an enemy encounter, print the appropriate statement and initialize attack sequence.
    else:
        print("\tAn enemy! Uh-oh you encounter...")
        print(f"\t{encounter}")

        fightAction(playerAvatar, encounter)

    # Check if avatar is dead. If so stop playing and break while statement.
    if playerAvatar.health <= 0:
        keepPlaying = False
        break

    # Delete the encounter from the queue.
    del encounters[0]
    # Add new encounter.
    encounters.append(generateEncounter())

    # Allow the player to continue on or escape.
    print("Choices: ")
    print("\t1. Continue")
    print("\t2. Escape")
    encounterChoice = int(input("Now you have a choice... Continue on or Escape (1-2): "))

    # While loop to make sure entered choice is valid.
    while encounterChoice < 1 or encounterChoice > 2:
        encounterChoice = int(input("Invalid Choice... Choose again: "))

    # If encounter choice is 2, then keep playing should be false.
    if encounterChoice == 2:
        keepPlaying = False

# If the avatar health is 0, then the avatar is dead, and the game is over.
if playerAvatar.health <= 0:
    print("\nYou have been killed... Better luck next time!")
else:
    print("\nYou successfully extracted from the cave system and made it out with your loot.")

# Print the user's stats.
print("Thank you for playing! Here are your stats:")
print(f"\tAvatar: {playerAvatar}")
print(f"\tEncounters: {playerAvatar.encounters}")
print(f"\tKills: {playerAvatar.kills}")