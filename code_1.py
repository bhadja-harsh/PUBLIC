from shared_utils import get_int, collect_items

n = get_int("Enter the number of students: ")


def collect_student(i):
    roll_no = get_int(f"Enter roll number of student {i+1}: ")
    name = input(f"Enter name of student {i+1}: ")
    age = get_int(f"Enter age of student {i+1}: ")
    return (roll_no, name, age)


students = collect_items(n, collect_student)

roll_no, names, ages = zip(*students)
roll_no = list(roll_no)
names = list(names)
ages = list(ages)

print(f"Roll numbers: {roll_no}")
print(f"Names: {names}")
print(f"Ages: {ages}")
