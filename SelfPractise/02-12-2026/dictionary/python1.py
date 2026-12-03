# d = {
#     "name" : "Hitesh Patwa",
#     "age"  : 22,
#     "marks": 90
# }

# val = d.pop("g","Not Found")
# print(val)
# print(d)

# del d["age"]
# print(d)


# print("marks" in d)


# scores = {
#     "A": 10,
#     "B": 20,
#     "C": 30
# }

# print(scores.keys())
# print(scores.values())
# print(scores.items())

# for key,val in scores.items():
#     print(key, val)


# arr = [2, 2, 3, 2, 5, 3]
# d1 = {}
# for val in arr:
#     d1[val] = d1.get(val,0) + 1


# for key,val in d1.items():
#     print(key,val)


# s = [4, 1, 4, 2, 1, 4]
# d2 = {}
# for val in s:
#     d2[val] = d2.get(val,0) + 1


# print(d2[4])
# print(d2[1])
# print(d2.get(10, 0))


""" 
    not hashable
    will give error
"""
# d = {
#     [1, 2]: "something"
# }
# print(d)

ans = {x: x * 2 for x in [1, 5, 10]}
print(ans)

data = {
    "user1": {
        "score": 100
    }
}
print(data["user1"]["score"])