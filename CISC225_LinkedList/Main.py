# Nathaniel C. Moratto
# February 24th, 2025
# Lab 5 - Complete Linked List

# Imports
from LinkedList import LinkedList

myFirstList = LinkedList()
myFirstList.add_to_tail(1)
myFirstList.add_to_tail(2)
myFirstList.add_to_tail(3)

mySecondList = LinkedList()
mySecondList.add_to_tail(4)
mySecondList.add_to_tail(5)
mySecondList.add_to_tail(6)

myFirstList = myFirstList + mySecondList
print(myFirstList)

# # Create new Linked List
# my_linked_list = LinkedList()
# print(my_linked_list)
#
# my_linked_list.add_to_head(10)
# print(my_linked_list)
#
# my_linked_list.add_to_tail(5)
# print(my_linked_list)
#
# my_linked_list.add_to_head(8)
# print(my_linked_list)
#
# if my_linked_list.is_empty():
#     print("Linked List is empty.")
# else:
#     print("Linked List is not empty.")
#
# oldData = my_linked_list.remove_from_head()
# print(f"Removed Data: {oldData}")
# print(my_linked_list)
#
# my_linked_list.add_to_tail(2)
# print(my_linked_list)
#
# oldData = my_linked_list.remove_from_tail()
# print(f"Removed Data: {oldData}")
# print(my_linked_list)
#
# my_linked_list.clear()
# print(my_linked_list)
#
# if my_linked_list.is_empty():
#     print("Linked List is empty.")
# else:
#     print("Linked List is not empty.")