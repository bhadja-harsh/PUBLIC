from shared_utils import get_int, create_dict_from_input, merge_dicts

n1 = get_int("How many elements in Dictionary 1? ")
dict1 = create_dict_from_input(n1, value_type=int)

n2 = get_int("How many elements in Dictionary 2? ")
dict2 = create_dict_from_input(n2, value_type=int)

n3 = get_int("How many elements in Dictionary 3? ")
dict3 = create_dict_from_input(n3, value_type=int)

dict4 = merge_dicts(dict1, dict2, dict3)

print("Concatenated Dictionary:", dict4)
