# Nathaniel C. Moratto
# March 10th, 2025
# Project 1 - Stock Class

class Stock:
    def __init__(self, amount, paid_per_stock):
        self.amount = amount
        self.paid_per_stock = paid_per_stock

    # Returns the amount of stocks, price per each stock, and the total cost of this group.
    def __repr__(self):
        return f"{self.amount} @ ${self.paid_per_stock} Each. (${self.paid_per_stock * self.amount})"