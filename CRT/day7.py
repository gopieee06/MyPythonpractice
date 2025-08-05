# myDict = {
    # "name" : "Gopi",
    # "age" : 20,
    # "student" : True,
    # "sub" : ["Python", "Java", "C++"],
# }
# myDict["marks"] = [90, 80, 70]

# print(myDict)
# print(myDict.items())
# print(myDict.keys())
# print(myDict.values())
# print(myDict.get("sum"))

# myDict1 = {
#     "mail" : "gopianem424@gmail.com",
# }
# myDict.update(myDict1)
# print(myDict)


#storing 2  values for key
# myDict = {
#     "table" : ["a piece of furniture","list of facts and figures"],
#     "cat" : "a small animal"
# }

# print(myDict["table"])
# print(myDict["cat"])


#storing marks for subs in dictionary
# myDist = {}
# n = int(input("Enter the no.of subs : "))
# for i in range(1,n+1):
#     sub = input(f"Enter the name of the subject {i}: ")
#     marks = int(input(f"Enter the marks for subject {sub} :"))
#     # myDist[sub] = marks
#     myDist.update({sub: marks})
# print(myDist)


#key squares
# myDict = {}
# for i in range(1,11):
#     myDict.update({i:i*i})

# print(myDict)

#frequency counter 
# myDict = {
#     "paragraph" : "Hi my name is gopi, and iam pursuing btevh 4rt year in clg kommuri pratapreddy clg",

# }
# j,count=0,0
# for i in myDict.values():
#     target = "i"
#     if i[j] == target:
#         cout +=1
#         j += 1
# print(count)


#functions for lenth of list
# def lengthOfList(myList):
    # count = 0
    # for  i in myList:
        # count +=1
    # return count

# myList = [8,6,4,7,8,4,4,33]
# print(lengthOfList(myList))

# function for printing the list in one line
# def printList(myList):
    # for i in myList:
        # print(i,end=" ")
# printList(myList)

#function that converts USD to INR
# def UsdtoInr(Usd):
    # Inr = Usd * 86.5
    # print(f"Inr for the USD {Usd} is {Inr}")
# Usd = float(input("Enter the USD : "))
# UsdtoInr(Usd)

#function for factorial of a number 
# def factorial(n):
    # for i in range(n-1,0,-1):
        # n *= i
    # return n

#function for factorial of a number recursive funtion
def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n * factorial(n-1)
    
n = int(input("Enter a number : "))
print(f"factorial of number {n}! is {factorial(n)}")
