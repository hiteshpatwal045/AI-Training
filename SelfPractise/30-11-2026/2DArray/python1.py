# ===========================
# 2D Array
# ===========================

# employees = [
#     [101, "Hitesh", 50000],
#     [102, "Rahul", 45000],
#     [103, "Priya", 60000]
# ]

# # print(employees)
# print(employees[1])

# for emp in employees:
#     print(f"{emp[1]}  {emp[2]}")

for i in range(0,6):
    print(i,end="->")
    for j in range(i,6):
        print(f"{j},",end="")
    print()