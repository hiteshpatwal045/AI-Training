str = [
    "1. Writing to file\n",
    "2. This is Python language"
]

with open("output.txt", "r") as file:
    print(file.readline())

with open("output.txt", "r") as file:
    print(file.read())

with open("output.txt", "r") as file:
    print(file.readlines())

