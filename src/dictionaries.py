"""Dictionary operations module.

Provides functions for:
- Concatenating multiple dictionaries (DICTIONARY 1)
- Checking if a dictionary is empty (DICTIONARY 2)
- Finding min/max salaries per department (DICTIONARY 3)
- Computing character frequency (DICTIONARY 4)
- Computing a grocery bill (DICTIONARY 5)
"""


def concatenate_dicts(*dicts):
    """Concatenate multiple dictionaries into one.

    Later dictionaries override keys from earlier ones.

    Args:
        *dicts: Variable number of dictionaries to merge.

    Returns:
        A single merged dictionary.
    """
    result = {}
    for d in dicts:
        result.update(d)
    return result


def is_dict_empty(d):
    """Check whether a dictionary is empty.

    Args:
        d: Dictionary to check.

    Returns:
        True if the dictionary has no keys, False otherwise.
    """
    return len(d) == 0


def department_salary_stats(employees):
    """Compute min and max salary for each department.

    Args:
        employees: Dict mapping department number to a list of
            (roll_number, salary) tuples.

    Returns:
        Dict mapping department number to a dict with 'min' and 'max' salary.

    Raises:
        ValueError: If a department has no employees.
    """
    stats = {}
    for dept, emp_list in employees.items():
        if not emp_list:
            raise ValueError(f"Department {dept} has no employees")
        salaries = [salary for _, salary in emp_list]
        stats[dept] = {"min": min(salaries), "max": max(salaries)}
    return stats


def char_frequency(string):
    """Compute character frequency in a string.

    Args:
        string: Input string.

    Returns:
        Dictionary mapping each character to its count.
    """
    freq = {}
    for ch in string:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    return freq


def compute_grocery_bill(prices, quantities):
    """Compute total grocery bill and line items.

    Args:
        prices: Dict mapping item name to unit price.
        quantities: Dict mapping item name to quantity purchased.

    Returns:
        Tuple of (line_items, total) where line_items is a list of
        dicts with 'item', 'quantity', 'price', and 'subtotal' keys,
        and total is the sum of all subtotals.
        Items in quantities but not in prices are skipped with a warning entry.
    """
    line_items = []
    total = 0.0
    warnings = []

    for item, qty in quantities.items():
        if item in prices:
            subtotal = prices[item] * qty
            line_items.append({
                "item": item,
                "quantity": qty,
                "price": prices[item],
                "subtotal": subtotal,
            })
            total += subtotal
        else:
            warnings.append(item)

    return line_items, total, warnings
