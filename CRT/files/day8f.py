# fileName = open('text.txt','r')
# data = fileName.read()
# for i in data:
    # line = fileName.readline()
# print(line)
# print(data)
# fileName.close()

# import os
# os.rename('gopi.txt','text.txt')

#writing in file
# file = open('practice.txt','w')
# # file.write('Hi every one.\nwe are learning file handling i/o\nusing python.\ni like programming in python')
# file.close()

#replacing in file
# file = open('practice.txt')
# data = file.read()
# data = data.lower()
# print(data)
# Newdata = data.replace('python','javascript')
# print()
# file = open('practice.txt','w')
# file.write(Newdata)
# file.close()
# print(Newdata)


#finding a word in file
# file = open('practice.txt','r')
# data = file.read()
# Newdata=data.find('learning')
# print(f"Word found at index : {Newdata}")
# # file = open('practice.txt','r')
# # data2 = file.read(Newdata+len('learning'))
# # print(data2)
# file.close()

#lambda function
# def addSum(a,b):
    # return a + b
# print(f"Function: {addSum(10,20)} ")
# add = lambda x,y : x+y
# print(f"lambda function: {add(10,40)} ")

#condition using lambda
# a = lambda x,y : x if x>y else y
# print(a(2,3))

# squares of a nunmber using lambda function
# sqr = lambda x: x**2
# n = int(input("Enter number : "))
# print(f"Square of a number using lambda fuction {sqr(n)}")


#map function map(data type,data.split())
# lst = list(map(int,input().split(" ")))
# print(lst)


#List input using map function
# myList = list(map(int,input("Enter elements of list using a comma : ").split(",")))
# sqrList = list(map(lambda x:x**2,myList))
# print(f"List of squares of elements in list : {(sqrList)}")


#Exception Handling

# import string
# import random
# a = string.ascii_letters + string.digits + "!@#$%&*()_-"
# n = int(input("Enter the length of the password : "))
# password = ""
# for i in range(n):
    # password  += random.choice(a)
# print(password)

# a = "Hello Worls Python"
# c=a.split()
# # print(c)
# b = c.join(",")
# print(b)

