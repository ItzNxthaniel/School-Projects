# Nathaniel C. Moratto
# February 24th, 2025
# Lab 5 - Node Class

# Class Node
class Node:
    # Init with the data object.
    def __init__(self, data):
        self.data = data
        # Always prepare this Node to be the last. Can be overwritten in the Linked List.
        self.next = None

    # Representation of the node. Returns the Node's Data.
    def __repr__(self):
        return f"{self.data}"