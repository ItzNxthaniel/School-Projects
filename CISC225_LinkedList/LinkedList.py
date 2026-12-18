# Nathaniel C. Moratto
# February 24th, 2025
# Lab 5 - Linked List Class

# Importing Node
from Node import Node

class LinkedList:
    # Initialize an empty linked list.
    def __init__(self):
        self.head = None
        self.tail = None

    # Gets all nodes in the chain and joins them.
    def __repr__(self):
        nodes = []
        current = self.head
        while current:
            nodes.append(repr(current.data))
            current = current.next

        return " -> ".join(nodes)

    def __add__(self, other):
        if other.head is not None:
            self.tail.next = other.head
            self.tail = other.tail

        return self

    # Add an item to the start of the list.
    def add_to_head(self, data):
        # Create a new node.
        new_node = Node(data)

        # Set the next of the Node to be the current head.
        new_node.next = self.head

        if self.head is None:
            self.tail = new_node

        # Set this head to the new node.
        self.head = new_node

    def add_to_tail(self, data):
        new_node = Node(data)

        if self.tail is not None:
            self.tail.next = new_node
        else:
            self.head = new_node  # If the list was empty, set head to new node

        self.tail = new_node

    def remove_from_head(self):
        if self.head is None:
            return None

        data = self.head.data
        self.head = self.head.next

        if self.head is None:
            self.tail = None

        return data

    def remove_from_tail(self):
        if self.head is None:  # Case: Empty list
            return None

        if self.head.next is None:  # Case: Only one node
            data = self.head.data
            self.head = None
            self.tail = None  # Ensure tail is also None
            return data

        # Traverse to the second-to-last node
        previous = None
        current = self.head
        while current.next is not None:
            previous = current
            current = current.next

        # Remove the last node
        previous.next = None
        return current.data

    # Search for a value and returns true or false.
    def has_value(self, value):
        current = self.head
        while current:
            if current.data == value:  # Correct equality check
                return True
            current = current.next
        return False

    # Set head to None making it empty and throwing all old values to the Garbage Collection.
    def clear(self):
        self.head = None
        self.tail = None

    # Checks if the head is None and if so, then it is empty.
    def is_empty(self):
        return self.head is None