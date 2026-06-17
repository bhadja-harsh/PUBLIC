from shared_utils import get_int, get_float

n = get_int("Enter number of grocery items: ")

prices = {}
for i in range(n):
    item = input(f"\nEnter name of item {i+1}: ")
    price = get_float(f"Enter price of {item}: ")
    prices[item] = price

quantities = {}
for i in range(n):
    item = input(f"\nEnter name of item {i+1} for quantity: ")
    qty = get_int(f"Enter quantity of {item}: ")
    quantities[item] = qty

total = 0
for item in quantities:
    if item in prices:
        total += prices[item] * quantities[item]
    else:
        print(f"Warning: {item} not found in price list.")

print("\n----- BILL DETAILS -----")
for item in quantities:
    if item in prices:
        print(f"{item} : {quantities[item]} x {prices[item]} = {quantities[item] * prices[item]}")

print("\nTotal Bill Amount =", total)
