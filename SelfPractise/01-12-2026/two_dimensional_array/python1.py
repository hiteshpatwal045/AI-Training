employees = [
    [101, "Hitesh", "IT", 50000],
    [102, "Rahul", "HR", 45000],
    [103, "Priya", "IT", 60000],
    [104, "Aman", "Finance", 55000]
]


# task 1 print priya

# for row in employees:
#     for value in row:
#         if value == "Priya":
#             print(value)
#         if value == 55000:
#             print(value)


# task 2 print only names

# for row in employees:
#     print(row[1])


# task 3 Print only employees whose salary is >= 50000:

# for row in employees:
#     if row[3] >= 50000:
#         print(row)

# task 4 Use row unpacking: for emp_id, name, department, salary in employees:

# for id, name, dep, salary in employees:
#     print(id, name, dep, salary)


# task 5 Flatten it into: [1, 2, 3, 4, 5, 6, 7, 8, 9]
# First do it with nested for loops, then try the list-comprehension version.

numbers = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# res = [
#     num
#     for row in numbers
#     for num in row
# ]
# print(res)


# arr = []
# # for row in numbers:
# #     for val in row:
# #         arr.append(val)
# # print(arr)


# 2D Initialization
# row = 5
# cols = 4

# a = [
#     [0 for _ in range(cols)]
#     for _ in range(row)
# ]
# for row in a:
#     print(row)
# print(a)

nums = [1,2,3,4,5,6,7,8,9]
for i in nums:
    print(i, end=" ")
print()
print(*nums)