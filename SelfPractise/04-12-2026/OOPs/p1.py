# class Student:
#     college = "ABC"

#     def study(self):
#         print("Studying")

# obj1 = Student()
# obj1.study()

# class School:
#     school = "Shri Guru Ram Rai Public School"

#     def __init__(self):
#         self._name = "Hitesh❤️"

#     def study(self):
#         return "11th Standard"


# obj2 = School()
# print(obj2._name)

# obj3 = School()
# print(id(obj2))
# print(id(obj3))


# class C1:
#     pass

# s1 = C1()
# print(s1.__dict__)
# s1.name = "Hitesh"
# s1.age = 22
# print(s1.__dict__)

# s = [1, 2, 3, 4, 5]

# length = s.__len__()
# length2 = len(s)
# print(length)
# print(length2)




class Bank:
    def __init__(self):
        self.balance = 12034
    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        if self.balance - amount < 0:
            self.balance = 0
        self.balance -= amount

b = Bank()
b.deposit(5000)
print(b.balance)
