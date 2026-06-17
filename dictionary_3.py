from shared_utils import get_int, collect_items

num_dept = get_int("Enter number of departments: ")


def collect_employee(_):
    roll = get_int("Enter employee roll number: ")
    salary = get_int("Enter salary: ")
    return (roll, salary)


employees = {}
for i in range(num_dept):
    dept_no = get_int("Enter Department number: ")
    num_emp = get_int("Enter number of employees in this department: ")
    employees[dept_no] = collect_items(num_emp, collect_employee)

for dept, emp_list in employees.items():
    salaries = [salary for _, salary in emp_list]
    print(f"\nDepartment {dept}:")
    print("Minimum Salary:", min(salaries))
    print("Maximum Salary:", max(salaries))
