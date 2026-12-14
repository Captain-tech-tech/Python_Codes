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



