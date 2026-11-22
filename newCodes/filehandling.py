# storing valid data in the list from raw data list
def set_marks(marks):
    if type(marks) != int and type(marks) != float:
        raise TypeError("Invalid type data is entered!")
    if marks < 0 or marks > 100:
        raise ValueError("Invalid value is entered")
    return marks

correct = []
mark = [3,7,"34","r"]

for i in mark:
    try:
        correct.append(set_marks(i))
    except (ValueError, TypeError) as e:
        print("oho : ",i," is invalid causing",type(e).__name__,":",e)


print("Valid marks : ",correct)




# data = []
# with open("items.csv","r") as f:
#     for line in f:
#         data.append(line.strip().split(","))

# for r in data[1:]:
#     for c in range(2,6):
#         r[c] = float(r[c])

# data[0].append("averages")

# for r in data[1:]:
#     length = len(r[2:])
#     s = 0
#     for c in range(2,6):
#         s += r[c]
#     aver = s/length
#     r.append(aver)

# newdata = []
# for r in data:
#     r = [str(c) for c in r]
#     newdata.append(r)

# # for r in newdata:
# #     print(','.join(r))

# # newfile = os.path.join("generalpracticeoncodes","updateddata.csv")

# # print(newfile)

# with open("updatedData.csv","w") as f:
#     for r in newdata:
#         out_line = ','.join(r)
#         f.write(out_line+"\n")











# while True:
#     try:
#         number = int(input("Enter a number : "))
#         break
#     except:
#         print("Brother you entered, wrong number, try again")

# print("bye bye, see you soon")





# x = 5     
# try:
#     z = calculator('div', 4, x)
#     y = 2 * z
#     f = open('missing-file.txt', 'r')
#     print(f.read())
# except ZeroDivisionError:
#     print("Do not ask me to divide by 0 please.")
# except FileNotFoundError:
#     print("File not found")
# print("Finished!")




# import os
# os.remove("/home/atif/different_languages_codes/generalpracticeoncodes/hello.txt")

# f=open("hello.txt","w")
# f.write("What are you doing here, are you gonna come to peshawar next month")
# f.close()


# f=open("hello.txt","a")
# f.write("\nWhat the heck are you doing here, are you out of your mind")
####    writelines()     for writing multiple lines at once

# f.close()

# f=open("hello.txt",'r')
# data=f.read()
# print(data)
# f.close()





################################### readlines()
# Reads all lines.
# Returns them as a list.
# Each line is a separate string (usually ending with \n, except possibly the last line).
# Use readlines() when you need all lines stored individually in a list, such as for looping or indexing.

################################ readline() concept 
# Reads only one line.
# Stops when it reaches a newline (\n).
# Moves the cursor to the beginning of the next line.


############################## showing cursor position
# print(file.tell())
# Example:
# 6




######################## moving cursor to beginning
# Moves cursor.
# file.seek(0)
# Moves to beginning.

##################### for checking if file exists
# import os
# print(os.path.exists("data.txt"))





###############  encoding="utf-8"
# encoding="utf-8"
# This tells Python:
# "Use UTF-8 rules to convert the file's bytes into readable text."

# Read all bytes from the file.
# Decode them using UTF-8.
# Display readable text.
# if even your file contain emoji or other language words other than english, it will display it correctly

##
# with open("data.txt", "w", encoding="utf-8") as file:
#     file.write("پاکستان ❤️ ")       # this is an important use of utf-8 encoding
# with open("data.txt", "r", encoding="utf-8") as f:
#     print(f.read())




# json rules :
# keys must be string 
# use double quotes 
# it can't contain comments 

# JSON object is converted into dictionary in python and array is converted into list in python 

# Function	    Input	            Output
# load()	    File	            Python object (dictionary,list)
# Use when: Reading configuration files, Reading API response data saved to disk, Loading datasets
## if a file is present in the current directory and you wanna print, then use load 

# loads()	    String	            Python object (dic,list)
## if your code contain a string and you wanna convert it into python object use loads 

# dump()	    Python object	    File
# Use for Saving API responses, Writing configuration files, Exporting data

# dumps()	    Python object	    JSON string

# filename = os.path.join("res","course.json")

# with open(filename, "r") as f:
#     data_py_obj = json.load(f)

# json_string = json.dumps(data_py_obj, indent=4)

# again_py_obj = json.loads(json_string)

# with open("jsondata.json", "w") as f:
#     json.dump(again_py_obj, f)

# with open("jsondata.json", "r") as f:
#     data = json.load(f)





# def check_marks(marks):
#     if type(marks) != int and type(marks) != float :
#         raise TypeError("Marks must be an integer or float value")
    
#     if marks < 0 or marks > 100:
#         raise ValueError("Marks can't greater than 100, or less than 0")


# marks = ["Ninty",34,120,45,98,"twenty five",132,45]

# for m in marks:
#     try:
#         check_marks(m)
#         print("Saved : ",m)
#     except (ValueError, TypeError) as e:
#         print("Number : ",m,"is discorted b/c of --->",type(e).__name__, e)



# import os
# numbers_file = os.path.join("res", "numbers.txt")

# with open(numbers_file, "w") as f:
#     f.write("10\n20\nabc\n30.2\nNA\n")

# def total_of_file(filename):
#     total = 0
#     badnumbers = 0
#     with open(filename, "r") as f:
#         for line in f:
#             try:
#                 total = total + float(line)
#             except:
#                 badnumbers += 1

#     return total, badnumbers

# sum, wrong = total_of_file(numbers_file)
# print("Sum : ",sum,"\nWrong numbers : ",wrong)






# filename = os.path.join("res","students.csv")
# with open(filename,"r", newline="") as f:
#     reader = csv.reader(f)

#     header = next(reader)
#     rows = list(reader)

# for i in range(len(header)):
#     for k in rows:
#         print(header[i]," : ",k[i])




# import os
# numbers_file = os.path.join("res", "numbers.txt")

# with open(numbers_file, "w") as f:
#     f.write("10\n20\nabc\n30.2\nNA\n")

# def total_of_file(filename):
#     total = 0
#     badnumbers = 0
#     with open(filename, "r") as f:
#         for line in f:
#             try:
#                 total = total + float(line)
#             except:
#                 badnumbers += 1

#     return total, badnumbers

# sum, wrong = total_of_file(numbers_file)
# print("Sum : ",sum,"\nWrong numbers : ",wrong)






# filename = os.path.join("res","students.csv")
# with open(filename,"r", newline="") as f:
#     reader = csv.reader(f)

#     header = next(reader)
#     rows = list(reader)

# for i in range(len(header)):
#     for k in rows:
#         print(header[i]," : ",k[i])

