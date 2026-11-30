
# ==================================
# Topic - List Comprehension
# ==================================


# A list comprehension is a compact way to create a new list by looping over an iterable.

salaries = [30000, 50000, 60000, 40000, 70000]

res = [
    sal for sal in salaries if sal >= 40000
]
print(res)