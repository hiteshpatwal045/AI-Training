# t = (10, 20, [1, 2, 3])

# # t[0] = 100

# t[2].pop()
# t[2].extend([4, 5, 6])
# t[2].append(7)
# print(t)


# t2 = (10, 20, 30)

# t2 = (100, 200, 300)

# print(t2)


# t4 = (10, [20, 30], 40)
# t4[1].append(50)
# print(t4)


# t5 = (10, 20, 30, [1, 1], 50, -1, 999)

# t6 = ("Hitesh", 101, "A01", 200.0)
# a, b, c, d = t6

# for ind, val in enumerate(t6):
#     print(f"{ind} : {type(val)}")



def add(a, b):
    return a+b, max(a,b) - min(a,b)

res = add(1,2)
add, diff = res
print(f"addition : {add} , difference : {diff}")
t8 = (1,2,3,4,(5,6),9,10)
print(hash(t8))

B = (1, "Python", 3.5)
print(hash(B))