from shared_utils import get_int, collect_items

n = get_int("Enter the number of tuples: ")


def collect_tuple(i):
    elements = input(f"Enter the elements for tuple {i+1} (separated by space): ").split()
    return tuple(elements) if elements else ()


tuple_list = collect_items(n, collect_tuple)
tuple_list = [tup for tup in tuple_list if tup]

print("List after removing empty tuples:", tuple_list)
