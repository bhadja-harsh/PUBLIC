from shared_utils import get_int, create_dict_from_input

n = get_int("How many elements in dictionary? ")
my_dict = create_dict_from_input(n)

if not my_dict:
    print("Dictionary is empty")
else:
    print("Dictionary is not empty")
