# ===========================
# List Comprehension
# ===========================


# Task 1  create [10, 20, 30, 40, 50]
print("Task to create a list [10, 20, 30, 40, 50] from the given list")
numbers = [1, 2, 3, 4, 5]
res = [num * 10 for num in numbers]
print(res)

# Task 2  create a list containing only even numbers.
numbers = [10, 15, 20, 25, 30, 35]
res = [num for num in numbers if num % 2 == 0]
print("\nTask to create a list of even numbers only ")
print(res)

# Task 3 create a list with upper ['HITESH', 'RAHUL', 'PRIYA']
names = ["hitesh", "rahul", "priya"]
res = [str.upper() for str in names]
print("\nTask to create upper case all the string in the list:")
print(res)


# Task 4 create a list containing only salaries greater than or equal to 50000.

salaries = [30000, 50000, 60000, 40000, 70000]
res = [val for val in salaries if val >= 50000]
print("\nTask to create a list containing only salaries greater than or equal to 50000")
print(res)


"""
Task 5:
Using those same salaries, create a new list where:
salary >= 50000 → "High"
salary < 50000 → "Low"

Expected Result: ['Low', 'High', 'High', 'Low', 'High']
"""

salaries = [30000, 50000, 60000, 40000, 70000]
res = ["High" if sal >= 50000 else "Low"
       for sal in salaries
       ]
print("\nCreate a new list for High and Low for the salary greater than 50000")
print(res)
