# #len of list using def function
# def len_list(list):
#     i=0
#     for j in list:
#         print(j,end=" ")
# lst = [1,2,3,4,5,6,"gopi",6,7,8,9]
# len_list(lst)

# #Factorial using def function
# def facorial(n):
#     fac=1
#     for i in range(1,n+1):
#         fac = fac*i
#     print(fac)
# facorial(7)

# #usd to indian rupee using def function
# def usd_to_inr(USDT):
#     inr=USDT*85.43
#     return inr
# usd = usd_to_inr(1000)
# print(usd)

# #odd or even list using def function
# lst = [10,22,3,45,6,7,34,56,43,65,76,8,35,566,45,34,76,67]
# even_num=[]
# odd_num=[]
# def evn_odd(lst):
#     for num in lst:
#         if num%2==0:
#             even_num.append(num)
#         else:
#             odd_num.append(num)
#     print("Even numbers are: ",even_num)
#     print("Odd numbers are: ",odd_num)
# evn_odd(lst)

# #function recursive
# def show(n):
#     if n==0:
#         return
#     print(n)
#     show(n-1)
# show(7)


# #factorial using recursive function
# def factorial(n):
#     if (n==0 or n==1):
#         return 1
#     else:
#         return n * factorial(n - 1)
# n=int(input("Enter a number: "))
# fac = factorial(n)
# print(fac)
# print(f"The factorial of {n}! is {fac}")


# #sum of n numbers using recursive function 
# def sum(n):
#     if n==0:
#         return  0
#     else:
#         return (n) + sum(n-1)

# num = int(input("Enter the number: "))
# print(sum(num))

# #recursive function for printing elements in list 
# def print_list(list,idx=0):
#     if idx == len(list):
#         return
#     else:
#         print(list[idx],end="")
#         print_list(list,idx+1)

# mail =["gopi","anem","424","@","gmail",".","com"]
# print_list(mail)

# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# target = 8
# print(lst)
# for i in lst:
#     if i == target:
#         print("Target Found")
#         break
#     else:
#         print("Target Not Found")
#         break

