# Nathaniel C. Moratto
# March 10th, 2025
# Project 1 - Stack Class

class Stack:
    def __init__(self):
        self.stack = []

    def __repr__(self):
        if len(self.stack) == 0:
            return "No Stocks"
        else:
            return "\n".join(repr(obj) for obj in self.stack)

    # Function to add to the end of the list.
    def push(self, value):
        self.stack.append(value)

    # Function to remove the last item added.
    def pop(self):
        return self.stack.pop()

    # Restore a value
    def Restore(self, value):
        self.stack.append(value)

    # Check if it's empty
    def isEmpty(self):
        return len(self.stack) == 0