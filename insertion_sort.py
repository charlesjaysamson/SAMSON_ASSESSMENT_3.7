"""Insertion Sort: builds a sorted list one element at a time."""


def insertion_sort(items, show_steps=True):
    """Return a new list sorted from A to Z (ascending) using Insertion Sort."""
    data = items[:]                      # copy so the unsorted array is not changed
    for i in range(1, len(data)):
        key = data[i]                    # element to insert
        j = i - 1
        while j >= 0 and data[j] > key:  # shift larger elements to the right
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = key                # place the key in its correct spot
        if show_steps:
            sorted_part = " ".join(data[:i + 1])
            rest = " ".join(data[i + 1:])
            print(f"  Pass {i:>2}: insert {key} -> [{sorted_part}] | {rest}")
    return data
