# #File open and reading
file = open('demo.txt',"r")
data= file.read()
print(data)
# line1 = file.readline()
# print(line1)
# line2=file.readline()
# print(line2)
# file.close()

# # creating a file with w/a
# file = open("demo.txt","a")
# file.write("\n After that c++")
# file.close()
# file = open('sample.txt',"a")
# file.write("Hi gopi!!!")
# file.close()

# with open("demo.txt","a+") as f:#r+ = r&overwrite, pointer = Start, Noo Truncate
#     f.write("Gopi!!")   #w+ = r&ow, pointer = data deleted so no mean of pointer(End|Start),Truncate
#     print(f.read())   #a+ = r&append, pointer = End, No Truncate
#     f.close()


# import os
# with open("demo.txt","w") as file: #with will automatically close the file 
#     file.write("Hi gopi")
# # os.remove("demo.txt")


# #creating a file 
# with open("practice.txt","w") as file:
#     file.write("Hi everyone\nwe are learning File I/O,\n")
#     file.write("Using Java.\nI like programming in Java.")


# # replacing the Java With Python
# with open("practice.txt","r") as f:
#     data = f.read()
# new_data = data.replace("Java","Python")
# print(new_data)
# with open("practice.txt","w") as f:
#     f.write(new_data)

# #Searching for an element "learning" using def
# def chech_for_word(word):
#     with open("practice.txt","r") as f:
#         data = f.read()
#         if word in data:
#             print("Found")
#         else:
#             print("Not Found")
# chech_for_word("Python")


# #def function for finding a word in which line
# def chek_for_word_in_line():
#     data =True
#     word = "programming"
#     with open("practice.txt","r") as f:
#         line_no = 1
#         while data:
#             data = f.readline()
#             if (word in data):
#                 return line_no
#             line_no+=1
#     return -1
# check = chek_for_word_in_line()
# print(check)


# #from file counting number of Even numbers
# with open("practice.txt","r") as f:
#     data = f.read()
#     # print(data)
# num = data.split(",")
# print(num)
# count=0
# for val in num:
#     if (int(val)%2==0):
#         count+=1
# print(count)

#Same but wirhout using split method
# with open("practice.txt","r") as f:
#     data = f.read()
# num =""
# count=0
# for i in range(len(data)):
#     if (data[i]==","):
#         if (int(num)%3==0 or int(num)==1):
#             count+=1
#         num=""
#     else:
#         num+=data[i]
# print(count)