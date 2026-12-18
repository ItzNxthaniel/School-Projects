# Nathaniel Moratto
# 09.04.24
# Coin Organization from Pennies

# Function to decide if the string needs an s or not.
def getplural(value: int) -> str:
    if value == 1:
        return ""
    else:
        return "s"
    
def getpluralpenny(value: int) -> str:
    if value == 1:
        return "Penny"
    else:
        return "Pennies"

# Get the amount of pennies the user has.
change = int(input("How many pennies do you have in your hand: "))

quarters = int(change / 25)
change %= 25

dimes = int(change / 10)
change %= 10

nickles = int(change / 5)
change %= 5

print(f"{quarters} Quarter{getplural(quarters)}, {dimes} Dime{getplural(dimes)}, {nickles} Nickle{getplural(nickles)}, and {change} {getpluralpenny(change)}")