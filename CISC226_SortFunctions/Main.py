# Nathaniel C. Moratto
# April 28th, 2025
# Lab 16 - Improved Sort Functions

# Imports
import random
import time

# Selection function.
def selectionSort(unsorted_list):
    # Start time
    start_count = time.time()
    for index in range(len(unsorted_list)):
        minimum = index

        for j_index in range(index + 1, len(unsorted_list)):
            # Select the smallest value
            if unsorted_list[j_index] == unsorted_list[minimum]:
                minimum = j_index

        # Place it at the front of the sorted end of the array.
        unsorted_list[minimum], unsorted_list[index] = unsorted_list[index], unsorted_list[minimum]

    # Return the sorted list and the end time (new time - start time)
    return unsorted_list, time.time() - start_count

# Insertion function.
def insertionSort(unsorted_list):
    # Start time
    start_count = time.time()

    for index in range(len(unsorted_list)):
        cursor = unsorted_list[index]
        pos = index

        while pos > 0 and unsorted_list[pos - 1] > cursor:
            # Swap the number down the list
            unsorted_list[pos] = unsorted_list[pos - 1]
            pos = pos - 1

        unsorted_list[pos] = cursor

    # Return the sorted list and the end time (new time - start time)
    return unsorted_list, time.time() - start_count

# Bubble function.
def bubbleSort(unsorted_list):
    # Start time
    start_count = time.time()
    def swap(index, j_index):
        unsorted_list[index], unsorted_list[j_index] = unsorted_list[j_index], unsorted_list[index]

    n = len(unsorted_list)
    swapped = True

    x = -1
    while swapped:
        swapped = False

        x = x + 1
        for i in range(1, n-x):
            if unsorted_list[i - 1] > unsorted_list[i]:
                swap(i - 1, i)
                swapped = True

    # Return the sorted list and the end time (new time - start time)
    return unsorted_list, time.time() - start_count

# Merge Sort function(s)
def mergeSort(unsorted_list):
    start_time = time.time()

    if len(unsorted_list) <= 1:
        return unsorted_list, (time.time() - start_time)

    mid = len(unsorted_list) // 2
    left_list, _ = mergeSort(unsorted_list[:mid])
    right_list, _ = mergeSort(unsorted_list[mid:])

    merged = merge(left_list, right_list, unsorted_list.copy())
    return merged, (time.time() - start_time)

def merge(left, right, merged):
    left_cursor, right_cursor = 0, 0
    while left_cursor < len(left) and right_cursor < len(right):
        if left[left_cursor] <= right[right_cursor]:
            merged[left_cursor+right_cursor] = left[left_cursor]
            left_cursor += 1
        else:
            merged[left_cursor+right_cursor] = right[right_cursor]
            right_cursor += 1

    for left_cursor in range(left_cursor, len(left)):
        merged[left_cursor + right_cursor] = left[left_cursor]

    for right_cursor in range(right_cursor, len(right)):
        merged[left_cursor + right_cursor] = right[right_cursor]

    return merged

# Quick Sort function(s)
def partition(unsorted_list, begin, end):
    pivot_index = begin
    for index in range(begin + 1, end + 1):
        if unsorted_list[index] <= unsorted_list[begin]:
            pivot_index += 1
            unsorted_list[index], unsorted_list[pivot_index] = unsorted_list[pivot_index], unsorted_list[index]

    unsorted_list[pivot_index], unsorted_list[begin] = unsorted_list[begin], unsorted_list[pivot_index]
    return pivot_index

def quickSortRecursion(unsorted_list, begin, end):
    if begin >= end:
        return

    pivot_index = partition(unsorted_list, begin, end)
    quickSortRecursion(unsorted_list, begin, pivot_index - 1)
    quickSortRecursion(unsorted_list, pivot_index + 1, end)

def quickSort(unsorted_list, begin=0, end=None):
    start_time = time.time()
    if end is None:
        end = len(unsorted_list) - 1

    quickSortRecursion(unsorted_list, begin, end)

    return unsorted_list, (time.time() - start_time)

# Heap Sort
def heapify(unsorted_list, n, i):
    largest = i # Init largest as root
    l = 2 * i + 1 # left = 2*i+1
    r = 2 * i + 2 # right = 2*i+2

    # See if left child of root exists and is greater than root
    if l < n and unsorted_list[i] < unsorted_list[l]:
        largest = l

    # See if right child of root exists and is greater than root
    if r < n and unsorted_list[largest] < unsorted_list[r]:
        largest = r

    # Change root if needed.
    if largest != i:
        unsorted_list[i], unsorted_list[largest] = unsorted_list[largest], unsorted_list[i]
        heapify(unsorted_list, n, largest)

def heapSort(unsorted_list):
    start_count = time.time()
    n = len(unsorted_list)

    # Build a maxheap.
    # Since last parent will be at n//2 we can start at that location.
    for i in range(n // 2, -1, -1):
        heapify(unsorted_list, n, i)

    # One by One extract elements
    for i in range(n - 1, 0, -1):
        unsorted_list[0], unsorted_list[i] = unsorted_list[i], unsorted_list[0]
        heapify(unsorted_list, i, 0)

    return unsorted_list, (time.time() - start_count)

def newTest():
    # Ask the user for list size, and recursively make sure it's safe.
    list_size = int(input("\nHow large would you like the list to be: "))
    while list_size <= 0 or list_size >= 1000000:
        list_size = int(input("List size must at least 1 and less than 1 Million, try again: "))

    # Populate the list using List Comprehension
    num_list = [random.randint(0, 10000000) for _ in range(list_size)]
    print(f"Generated unsorted list:\n{num_list}")

    # Call each sort function and get the time it took.
    selectionList, selectionTime = selectionSort(num_list.copy())
    insertionList, insertionTime = insertionSort(num_list.copy())
    bubbleList, bubbleTime = bubbleSort(num_list.copy())
    mergeList, mergeTime = mergeSort(num_list.copy())
    quickSortList, quickSortTime = quickSort(num_list.copy())
    heapSortList, heapSortTime = heapSort(num_list.copy())

    # Use min function to get the smallest value.
    # Key tells min to use the second variable of the tuple to calculate.
    fastest = min(
        ("selection", selectionTime),
        ("insertion", insertionTime),
        ("bubble", bubbleTime),
        ('merge', mergeTime),
        ('quicksort', quickSortTime),
        ('heapsort', heapSortTime),
        key = lambda x: x[1]
    )

    # Print each sorted list to verify.
    print(f"Selection List: {selectionList}")
    print(f"Insertion List: {insertionList}")
    print(f"Bubble List: {bubbleList}")
    print(f"Merge List: {mergeList}")
    print(f"Quick List: {quickSortList}")
    print(f"Heap List: {heapSortList}")

    # Print all the results.
    print("Time results:")
    print(f"\tSelection: {selectionTime:.2f} Seconds.")
    print(f"\tInsertion: {insertionTime:.2f} Seconds.")
    print(f"\tBubble: {bubbleTime:.2f} Seconds.")
    print(f"\tMerge: {mergeTime:.2f} Seconds.")
    print(f"\tQuicksort: {quickSortTime:.2f} Seconds.")
    print(f"\tHeapsort: {heapSortTime:.2f} Seconds.")

    # Uses the min function to grab the smallest value.
    print(f"\nThe fastest was {fastest[0]} with the winning time of {fastest[1]:.2f} Seconds!")

    # Redirect back to the main menu.
    mainMenu()

# Handle main menu actions.
def handleMainMenu(user_choice):
    match user_choice:
        # New Test
        case 1:
            newTest()
        # Quit
        case 2:
            return
        # Default option: not a valid option.
        case _:
            handleMainMenu(int(input("Incorrect choice, please try again: ")))

# Show the user the main menu:
def mainMenu():
    print("\nMain Menu - Please choose from the following options:")
    print("\t[1]: Complete a new test")
    print("\t[2]: Exit")

    handleMainMenu(int(input("Please choose an option from above: ")))

# Main program function, welcome and redirect to main menu.
def main():
    print("Hello! Welcome to Nathaniel's Sort Efficiency Tester!")
    mainMenu()

if __name__ == "__main__": main()