# print(type(4/2))
# print(type(4/3))
# print(type(4//2))
# print(type(4//3))

# and has a higher precendence than or operator


# n = input("Enter your name : ")
# print(n)


# a = 45
# b = 45
# print(a is b)  # if same values are stored inside the variables then it gives true
# c = 54
# print(c is a)

# x = [1,2,3,4]
# y = [1,2,3,4]
# print(x is y)
# print(x==y)

# z = 2
# print(z is 2)
# print(z is not 3)

# nums = [45,78,34,57,34,46]
# print(45 not in nums)
# print(34 in nums)


# student = {
#     "name": "Ali",
#     "age": 20
# }

# print("name" in student)  # it only look in keys for the value, if found True, else False 
# print("marks" not in student)
# print('Ali' in student.values())
# print('age' in student.values())



# marks = int(input("Enter your marks: "))

# grade = 'A' if marks > 86 else 'A-'
# print(grade)





# day = 3
# match day:
#     case 1:
#         print("Monday")
#     case 2:
#         print("Tuesday")
#     case 3:
#         print("Wednesday")
#     case _:
#         print("Invalid Day")




# marks = 88

# if marks >= 90:
#     grade = "A"
# elif marks >= 80:
#     grade = "B"
# elif marks >= 70:
#     grade = "C"
# elif marks >= 60:
#     grade = "D"
# else:
#     grade = "F"

# print("Grade:", grade)



# colors = ["red",'blue','white','yellow','pink','green','black']

# for j in enumerate(colors):
#     print(type(j))  # it returns tuple of index and value
#     print(j)

# for i, j in enumerate(colors):
#     print(type(i),type(j)) # the index is int and value is string here
#     print(i, j)



# names = ['Ali','Ahmad','Afzaal','Irshad','Bilawal','Nawaz']
# marks = [78,89,67,89,65,98]

# for n,m in zip(names, marks):
#     print(f"{n:<12} : {m}")

# dic = {
#     "name":"Muhammad Atif",
#     "cgpa":3.57,
#     "marks":1068
# }

# for i,j in dic.items(): # dictionary iterations
#     print(i,j)


# data = ""
# while data != "exit":
#     data = input("Enter something : ")

# while True:
#     choice = input("Enter q to quit : ")

#     if choice == "q":
#             break



# def data(name='atif',age=56):
#     print("Your name is ", name)
#     print("Your age is ", age)

# data()

# def square(n,m):
#     return n*m
# def add(n,m):
#     return n+m

# # print(square('a','b')) # it will give us error
# print(add('a','b'))
# print(square(4,5))

# def pow(x,n):
#     ans = 1
#     for i in range(n):
#         ans = ans*x

#     return ans

# print(pow(6,3))

# def evenchecker(num):
#     return num%2 == 0

# print(evenchecker(3))

# def findfactorial(num):
#     f = 1
#     while num != 0:
#         f *= num
#         num -= 1
#     return f

# print(findfactorial(6))




# num = 45
# def greet():
#     message = "Hello beautiful people"
#     print(message)

# message = "How are you brothers and sisters"
# print(message)
# # print(message) # function local variables can't be accessed here

# count = 0

# def modify():
#     global count
#     count += 1

# print(count)
# modify()
# modify()
# print(count)


# num = 34

# def show():
#     num = 45
#     print(num)
#     # global num
#     print(num)
# show()

# x = 'global'

# def fun():
#     x = 'enclosing'

#     def f():
#         x = 'local'
#         print(x)
#     f()
#     print(x)
# print(x)
# print(True) # True, False, None etc are built-in varibales
# fun()
# # LEGB Rule : If Python can't find the name in any of these four scopes, you get a NameError.



# square = lambda x,y,z: x+y*z
# print(square(2,3,4))

# add = lambda x,y,z=67: x+y+z
# print(add(45,23))


# def sq(n):
#     return n*n
# nums = [45,76,34,45,67,34]

# squares = list(map(lambda x:x*x,nums))
# square = list(map(sq,nums))
# print(squares)
# print(square)

# def is_even(n):
#     return n%2 == 0

# nums = [x for x in range(20)]

# even = list(filter(is_even, nums))
# evens = list(filter(lambda x:x%2==0,nums))
# print(even)
# print(evens)

# def details():
#     """
#     This is a practice docstring and this function do nothing
#     """
# print(details.__doc__)


# import math # importing complete module (.py file)
# from math import sqrt # importing a function from a module
# import math as m  # aliasing ofa module
# Package Structure
# myproject/
# │
# ├── main.py
# │
# └── mypackage/
#     ├── __init__.py
#     ├── math_utils.py
#     └── string_utils.py


# l = 'a,b,c,d,e,f'.split(',')
# print(type(l))
# print(type(l[0]))




# while True:
#     try:
#         age = int(input("Enter your age: "))
#         break
#     except ValueError:
#         print("Please enter digits only. Try again.")

# print("Your age is", age)





# fruits = ["apple", "banana", "mango"]

# try:
#     index = int(input("Enter index (0-2): "))
#     print("Fruit:", fruits[index])
# except IndexError:
#     print("Index out of range.")




# prices = {"pen": 50, "notebook": 120, "bag": 1500}

# item = input("Enter item name: ")

# try:
#     print("Price of", item, "is Rs.", prices[item])
# except KeyError:
#     print(item, "is not available.")




# data = ["10", "25", "abc", "40", "4.5", "7"]
# numbers = []

# for item in data:
#     try:
#         numbers.append(int(item))
#     except ValueError:
#         print("Skipping invalid value:", item)

# print("Valid numbers:", numbers)
# print("Sum:", sum(numbers))




# try:
#     a = float(input("Enter first number: "))
#     b = float(input("Enter second number: "))
#     op = input("Enter operator (+, -, *, /): ")

#     if op == "+":
#         print("Result =", a + b)
#     elif op == "-":
#         print("Result =", a - b)
#     elif op == "*":
#         print("Result =", a * b)
#     elif op == "/":
#         print("Result =", a / b)
#     else:
#         print("Unknown operator")

# except ValueError:
#     print("Please enter numeric values only.")
# except ZeroDivisionError:
#     print("Cannot divide by zero.")



# Output Questions
# 1
# a = 15
# b = 4

# a += b * 2
# b **= 2

# print(a)
# print(b)
# print(a // b)
# print(a % b)



# 2
# x = 10
# y = 20
# z = 5

# print(x < y and y > z)
# print(x > y or z < x)
# print(not (x == z))
# print(x < y and y < z or z == 5)


# 3
# a = [10, 20, 30]
# b = a
# c = [10, 20, 30]

# print(20 in a)
# print(40 not in a)
# print(a is b)
# print(a is c)  # it is false, if two variable have same values then it gives True
# d = 45
# e = 45
# print(d is e)
# print(a == c)



# 4
# x = 15

# if x > 20:
#     print("A")
# elif x > 10:
#     print("B")

# if x % 2 == 0:
#     print("Even")
# else:
#     print("Odd")

# print("Done")


# 5
# for i in range(1, 7):
#     if i == 3:
#         continue

#     if i == 5:
#         break

#     print(i, end=" ")



# 6
# x = 1
# total = 0

# while x <= 5:
#     total += x

#     if total > 6:
#         break

#     x += 1

# print(x)
# print(total)



# 7
# for i in range(1, 4):
#     for j in range(1, 4):
#         if i == j:
#             continue

#         print(i, j)




# 8
# names = ["Ali", "Ahmed", "Usman"]

# for index, name in enumerate(names, start=1):
#     if index == 2:
#         continue

#     print(index, name)



# 9
# a = [1, 2, 3, 4]
# b = ["A", "B", "C"]

# for x, y in zip(a, b):
#     print(x, y)



# 10
# def calculate(a, b=5):
#     a = a + b
#     return a * 2

# x = calculate(3)
# y = calculate(4, 2)

# print(x)
# print(y)
# print(calculate(10, 1))



# 11
# numbers = [1, 2, 3, 4, 5]
# result = list(map(lambda x: x ** 2 if x % 2 == 0 else x * 2, numbers))
# print(result)

# 12
# x = 100

# def outer():
#     x = 50

#     def inner():
#         global x
#         x = 200
#         print(x)

#     inner()
#     print(x)

# outer()
# print(x)

# 13
# numbers = [4, 2, 8, 1]

# print(len(numbers))
# print(max(numbers))
# print(sum(numbers))

# max = 100

# print(max)

# What happens here?
# print(max(numbers))
# max is a built-in function. When you run max = 100, you overwrite (shadow) that built-in function name 
# with the integer 100.
# 1. print(max) simply outputs 100.
# 2. print(max(numbers)) tries to call 100(numbers) as if the number 100 were a function, causing Python to 
# crash with a TypeError.

# del max 



# 14
# with open("test.txt", "w") as f:
#     f.write("Python\n")
#     f.write("Programming")

# with open("test.txt", "a") as f:
#     f.write("\nExam")

# with open("test.txt", "r") as f:
#     data = f.read()

# print(data)
# print(len(data))


# 15
# try:
#     x = 10
#     y = 0
#     print(x / y)

# except ZeroDivisionError:
#     print("Cannot divide by zero")

# except Exception:
#     print("Error occurred")

# else:
#     print("Success")

# finally:
#     print("Program ended")



# def test():
#     try:
#         return 10 / 2
#     except ZeroDivisionError:
#         return 0
#     finally:
#         print("Finally executed")

# result = test()
# print(result)



# 16
# import json

# data = {
#     "name": "Ali",
#     "marks": [80, 90, 70],
#     "passed": True
# }

# json_data = json.dumps(data)

# loaded = json.loads(json_data)

# print(type(json_data))
# print(type(loaded))
# print(loaded["marks"][1])
# print(loaded["passed"])
# print(len(loaded["name"]))


























