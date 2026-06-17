"""Shared utility functions for input collection and data processing."""


def get_int(prompt):
    """Get integer input from user."""
    return int(input(prompt))


def get_float(prompt):
    """Get float input from user."""
    return float(input(prompt))


def collect_items(count, collector):
    """Collect items by calling collector(i) for i in range(count).

    Args:
        count: Number of items to collect.
        collector: Callable taking an index (0-based) and returning an item.

    Returns:
        List of collected items.
    """
    return [collector(i) for i in range(count)]


def create_dict_from_input(count, key_prompt="Enter key: ",
                           value_prompt="Enter value: ", value_type=str):
    """Create a dictionary by prompting for key-value pairs.

    Args:
        count: Number of key-value pairs to collect.
        key_prompt: Prompt displayed when asking for each key.
        value_prompt: Prompt displayed when asking for each value.
        value_type: Callable to convert the raw value string (e.g. int, float).

    Returns:
        Dictionary of collected key-value pairs.
    """
    d = {}
    for _ in range(count):
        key = input(key_prompt)
        value = value_type(input(value_prompt))
        d[key] = value
    return d


def count_frequency(iterable):
    """Count the frequency of each element in an iterable.

    Returns:
        Dictionary mapping elements to their occurrence counts.
    """
    freq = {}
    for item in iterable:
        freq[item] = freq.get(item, 0) + 1
    return freq


def merge_dicts(*dicts):
    """Merge multiple dictionaries into one. Later dicts override earlier keys."""
    result = {}
    for d in dicts:
        result.update(d)
    return result
