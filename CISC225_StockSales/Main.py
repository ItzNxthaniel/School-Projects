# Nathaniel C. Moratto
# March 10th, 2025
# Project 1 - Stock Sales

from Stack import Stack
from Queue import Queue
from Stock import Stock

userStocks: Stack | Queue | None = None
userProfit: float = 0.00

# Handles buying stock for the user.
def buyStocks():
    # Print a welcome message to buying stocks.
    print("\nSo you want to purchase stocks. Well then let's get started.")

    # Continuously ask the user for the amount of stocks until it's at least 1.
    stockAmount: int = int(input("How many stocks would you like to purchase: ").strip())
    while stockAmount <= 0:
        stockAmount: int = int(input("You must buy at least 1 stock, enter amount again: ").strip())

    # Confirmation message
    print(f"Alright, you're buying {stockAmount} stocks.")

    # Continuously ask the user for the price of stocks until it's at least 0.01.
    stockPrice: float = float(input("What is the price per stock you're purchasing at: ").strip())
    while stockPrice < 0.01:
        stockPrice: float = float(input("Stock price must be at least 0.01, enter price again: ").strip())

    # Confirmation message.
    print(f"Got it, purchasing {stockAmount} @ ${stockPrice} each.")

    # Create new stock and add it to the stocks "database"
    newStock: Stock = Stock(stockAmount, stockPrice)
    userStocks.push(newStock)

    # Redirect to Main Menu.
    mainMenu()

# Handle selling stock logic.
def handleSellStocks(amount: int, price: float):
    global userProfit
    remainingStocks: Stock | None = None
    profitOrLoss: float = 0

    # While amount is not 0 and there are stocks to be sold continuously run.
    while amount > 0:
        # Get the next group of stocks to be sold/calculated.
        stock = userStocks.pop()

        # If stock.amount is exactly the amount to be sold, shorthand everything.
        if stock.amount == amount:
            # Calculate profit & loss, add to the total for this sale.
            profitOrLoss += (amount * price) - (stock.amount * stock.paid_per_stock)

            # Set amount to 0 since the desired amount can be sold.
            amount = 0
        # If the group of stocks is larger than the amount...
        elif stock.amount > amount:
            # Calculate profit & loss, add to the total for this sale.
            profitOrLoss += (amount * price) - (amount * stock.paid_per_stock)
            # Calculate remaining stocks, and identify it as a remainingStock
            remainingStocks = Stock(stock.amount - amount, stock.paid_per_stock)

            # Set amount to 0 since the desired amount can be sold.
            amount = 0
        # If the group of stocks is less then the amount.
        else:
            # Calculate profit & loss, add to the total for this sale.
            profitOrLoss += (stock.amount * price) - (stock.amount * stock.paid_per_stock)

            # Set the amount to amount - stock.amount, since there was not a sufficient amount in the first stock group.
            amount -= stock.amount

    # If there is a remaining stock, then restore it in the stock database where it was removed.
    if remainingStocks is not None:
        userStocks.restore(remainingStocks)

    # If profitOrLoss is greater than or equal to 0.01, consider it a profit.
    if profitOrLoss >= 0.01:
        print(f"\nYour profit from this sale is ${profitOrLoss}")
    # If profitOrLoss is less than 0.01, consider it a loss.
    elif profitOrLoss < 0.01:
        print(f"\nYour loss from this sale is (${1*profitOrLoss})")

    # Add profitOrLoss to overall profit/loss
    userProfit += profitOrLoss

    # Redirect to MainMenu.
    mainMenu()

# Handle initial sell stock.
def sellStocks():
    # Check if the user has any stocks to even sell.
    if userStocks is not None and userStocks.isEmpty():
        print("\nYou must have stocks to sell!")
        mainMenu()
        return

    # Welcome message.
    print("\nSo you want to sell stocks. Well then let's get started!")

    # Continuously ask for a sell amount that is greater than 0.
    sellAmount: int = int(input("How many stocks would you like to sell: ").strip())
    while sellAmount <= 0:
        sellAmount: int = int(input("You must sell at least 1 stock, enter amount again: ").strip())

    # Confirmation message
    print(f"Alright, you're selling {sellAmount} stocks.")

    # Continuously ask for the sell price that is at least 0.01.
    sellPrice: float = float(input("What is the price per stock you're selling at: ").strip())
    while sellPrice < 0.01:
        sellPrice: float = float(input("Stock price must be at least 0.01, enter price again: ").strip())

    # Confirmation message
    print(f"Got it, selling {sellAmount} @ ${sellPrice} each.")

    # Throw user input data into calculation formula.
    handleSellStocks(sellAmount, sellPrice)

# Show the user all their current stocks.
def viewStocks():
    print(f"\nYour Stocks:\n{userStocks}")

    mainMenu()

# Tell the user their profit/loss.
def viewProfitLoss():
    if userProfit >= 0:
        print(f"\nYour total profit is ${userProfit}")
    else:
        print(f"\nYour total loss is (${1 * userProfit})")

    mainMenu()

# Handles the main menu options.
def handleMainMenu(userChoice: int):
    match userChoice:
        case 1:
            buyStocks()
        case 2:
            sellStocks()
        case 3:
            viewStocks()
        case 4:
            viewProfitLoss()
        case 5:
            print("Goodbye!")
            return
        case _:
            handleMainMenu(int(input("You did not enter a valid action. Please choose again: ").strip()))

# Prints the main menu and calls handle main menu.
def mainMenu():
    print("\nMain Menu:")
    print("\t[1]: Buy Stocks")
    print("\t[2]: Sell Stocks")
    print("\t[3]: View Stocks")
    print("\t[4]: View Profit/Loss")
    print("\t[5]: Quit")

    userChoice: int = int(input("Choose an action! (Just enter the number you would like): ").strip())
    handleMainMenu(userChoice)

# Handle Main Function Options
def handleMain(userChoice: int):
    global userStocks

    match userChoice:
        case 1:
            print("You have chose FIFO! Setting up your database...")
            userStocks = Queue()
            mainMenu()
        case 2:
            print("You have chose LIFO! Setting up your database...")
            userStocks = Stack()
            mainMenu()
        case _:
            handleMain(int(input("You did not enter a valid option. Please choose again: ").strip()))

# Main Function! Welcomes the cool people!
def main():
    print("Welcome to the super duper cool stock sale tracker system by Nathaniel Moratto!")
    print("Let's get super duper started!")
    print("\t1. FIFO")
    print("\t2. LIFO")

    userChoice: int = int(input("To begin, please choose one of the above options to track your stocks. Just enter the number corresponding with what you desire: ").strip())
    handleMain(userChoice)

# Calls main, and begins the code.
main()