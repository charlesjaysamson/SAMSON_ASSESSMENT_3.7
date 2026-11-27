"""
Assessment 3.7: Sorting Algorithms
Create an array from a full name, then sort it with Insertion Sort.

Rules:
  - Two arrays: unsorted and sorted
  - Duplicate letters are discarded
  - Symbols (and spaces) are excluded

Run:  python main.py
"""
from insertion_sort import insertion_sort

FULL_NAME = "Charles Jay Samson"   # change this to your full name


def build_unsorted_array(full_name):
    """Keep only letters, uppercase them, and discard duplicates (first one stays)."""
    letters = []
    for ch in full_name:
        if not ch.isalpha():          # exclude symbols, spaces, numbers
            continue
        ch = ch.upper()
        if ch not in letters:         # discard duplicate letters
            letters.append(ch)
    return letters


def main():
    line = "=" * 52
    print(line)
    print(" ASSESSMENT 3.7: SORTING ALGORITHMS")
    print(" Sorting method: Insertion Sort")
    print(line)
    print(f"\nFull name: {FULL_NAME}")

    unsorted_array = build_unsorted_array(FULL_NAME)
    print("\nUnsorted array:")
    print(" ", unsorted_array)

    print("\nSorting steps:")
    sorted_array = insertion_sort(unsorted_array)

    print("\nSorted array:")
    print(" ", sorted_array)
    print("\n" + line)


if __name__ == "__main__":
    main()
