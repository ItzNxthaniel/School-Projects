# Nathaniel C. Moratto
# Wednesday, October 15th, 2025
# Dedup And Sort an Array

import random

"""
Requirements:
Write a program that efficiently deduplicates and sorts a list n integers and
prints out the original list, the value and count of removed duplicates and the resulting list.
Explain your rationale through comments and don't have any global variables.
"""

def dedup(list_in: list[int]) -> tuple[list[int], list[int]]:
    """
    Deduplication algorithm with an O(n) time complexity.
    Runs a loop that checks if the current element is in the list from the index after it.

    This does have an increased memory complexity, due to creating a copy of the list by slicing it,
    but it is not a big deal for this problem.

    We also run backwards through the list. We modify the copied list as we go and shrink the list,
    so if we go forward, we would have a different length by the time we reached the end, and cause a
    index out of range error.

    :param list_in: list[int] The list to deduplicate.
    :return: tuple[list[int], list[int]] The deduplicated list and a list of removed values.
    """
    dedup_list: list[int] = list_in.copy()
    removed_values: list[int] = []
    for i in range(len(dedup_list) - 1, -1, -1):
        if dedup_list[i] in dedup_list[i+1:]:
            old_value = dedup_list.pop(i)
            removed_values.append(old_value)

    return dedup_list, removed_values

def bubble_sort(list_in: list[int]) -> list[int]:
    """
    I used a bubble_sort because in this example it is efficient and also the easiest to implement,
    and the only one I have remembered. :)

    Bubble Sort has an O(n^2) time complexity and doesn't cause too much hit with a list of 100 integers, but if the
    list was larger, you would want to use a different sorting algorithm, such as quicksort.

    :param list_in: list[int] List after deduplication and after removing duplicates.
    :return: list[int] The sorted int list.
    """
    list_out = list_in.copy()

    is_sorted = True
    for i in range(len(list_out)):
        for j in range(len(list_out) - i - 1):
            if list_out[j] > list_out[j + 1]:
                list_out[j], list_out[j + 1] = list_out[j + 1], list_out[j]
                is_sorted = False

        if is_sorted: break

    return list_out

def clean_list(orig_list: list[int]) -> tuple[list[int], list[int], list[int]]:
    """
    Calls dedup and gets a tuple of list[int], list[int].
    Calls bubble_sort on the original list.

    :param orig_list: list[int] Original list of integers before any cleaning.
    :return: tuple[list[int], list[int], list[int]] Tuple containing the original list, the removed values, and the cleaned list.
    """
    (dedup_list, removed_values) = dedup(orig_list)
    cleaned_list = bubble_sort(dedup_list)

    return orig_list, removed_values, cleaned_list

def main():
    """
    Creates a random list of 100 integers, and calls clean_list to deduplicate and sort the list.

    :return: None
    """
    orig_list = [random.randint(0, 100) for _ in range(100)]
    (orig_list, removed_duplicates, cleaned_list) = clean_list(orig_list)

    print(f"Original List: {orig_list}")
    print(f"{len(removed_duplicates)} Removed Values: {removed_duplicates}")
    print(f"Cleaned List: {cleaned_list}")

if __name__ == "__main__": main()