# Nathaniel C. Moratto
# March 10th, 2025
# Project 1 - Queue Class

class Queue:
    def __init__(self):
        self.queue = []

    def __repr__(self):
        if len(self.queue) == 0:
            return "No Stocks"
        else:
            return "\n".join(repr(obj) for obj in self.queue)

    # Add to the end of the list.
    def push(self, value):
        self.queue.append(value)

    # Remove at the start of the list.
    def pop(self):
        return self.queue.pop(0)

    # Restore a value
    def restore(self, value):
        self.queue.insert(0, value)

    # Check if it's empty
    def isEmpty(self):
        return len(self.queue) == 0