"""Tuple operations module.

Provides functions for:
- Separating student records into individual lists (CODE 1)
- Removing empty tuples from a list (CODE 2)
- Modifying a tuple element at a given index (CODE 3)
"""


def separate_student_records(students):
    """Separate a list of (roll_no, name, age) tuples into individual lists.

    Args:
        students: List of tuples (roll_no, name, age).

    Returns:
        Tuple of (roll_numbers, names, ages) as separate lists.

    Raises:
        ValueError: If students list is empty.
    """
    if not students:
        raise ValueError("Student list cannot be empty")
    roll_nos, names, ages = zip(*students)
    return list(roll_nos), list(names), list(ages)


def remove_empty_tuples(tuple_list):
    """Remove empty tuples from a list of tuples.

    Args:
        tuple_list: List of tuples, some of which may be empty.

    Returns:
        New list with empty tuples removed.
    """
    return [tup for tup in tuple_list if tup]


def modify_tuple_element(original_tuple, index, new_value):
    """Modify a tuple element at a given index.

    Since tuples are immutable, this creates a new tuple with the
    element at the specified index replaced.

    Args:
        original_tuple: The tuple to modify.
        index: The index of the element to replace.
        new_value: The new value to insert.

    Returns:
        A new tuple with the element at index replaced.

    Raises:
        IndexError: If index is out of range.
    """
    if index < 0 or index >= len(original_tuple):
        raise IndexError(
            f"Index {index} out of range for tuple of length {len(original_tuple)}"
        )
    return original_tuple[:index] + (new_value,) + original_tuple[index + 1:]
