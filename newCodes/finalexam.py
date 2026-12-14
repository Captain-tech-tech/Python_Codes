# print(type(4/2))
# print(type(4/3))
# print(type(4//2))
# print(type(4//3))

# and has a higher precendence than or operator


# n = input("Enter your name : ")
# print(n)


a = 45
b = 45
print(a is b)  # if same values are stored inside the variables then it gives true
c = 54
print(c is a)

x = [1,2,3,4]
y = [1,2,3,4]
print(x is y)
print(x==y)

z = 2
print(z is 2)
print(z is not 3)

nums = [45,78,34,57,34,46]
print(45 not in nums)
print(34 in nums)