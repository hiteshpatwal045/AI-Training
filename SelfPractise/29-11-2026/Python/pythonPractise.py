# print("Hello World")
# data = [10, 20, 30, 40, 50, 60, 70, 80]

# print(data[2:5])
# print(data[:4])
# print(data[-3:])
# print(data[0::2])
# print(data[::-1])
# print(data[-1::-2])

# scores = [65, 90, 45, 80, 70]
# # Sort scores ascending using sort().
# print(f" ===> {scores}")
# arr = scores
# arr.sort()
# print(arr)
# print("\n")
# print(f" ===> {scores}")

# # Reset the list and sort it descending using sort().
# arr = scores
# arr.sort(reverse=True)
# print(arr)
# print("\n")

# print(f" ===> {scores}")
# # Reset it again and create a new ascending list using sorted() without changing scores.
# arr = scores

# result = sorted(arr)
# print(result)
# print(arr)
# print("\n")

# # Reverse the current order using reverse().
# arr = scores
# print(arr.reverse())
# print("\n")


# # Create a reversed copy using [::-1] while keeping the original unchanged.
# arr = scores
# get = list(reversed(arr))
# print(arr)
# print(get)
# print("\n")

# import copy

# original = [1,2,[3,4]]
# new = copy.deepcopy(original)


# new[0] = 2
# new[2][0] = 2
# new[2][1] = 2
# print(f"original array : {original}")
# print(f"New array : {new}")



#==================================
# Topic - zip
#==================================


# b = ["Hitesh","Singh","Patwal"]
# a = [1,2,3]
# c = ["A01","A02","A03"]

# res = dict(zip(a,zip(b,c)))
# # print(list(res))
# print(res)


# for i,j,k in zip(a,b,c):
#     print(i,j,k)


#==================================
# Topic - List Comprehension
#==================================


