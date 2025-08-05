# #permutation
# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n * factorial(n-1)

# def permutation(n,r):
#     return factorial(n) // factorial(n-r)
# n,r= 5,2
# p = permutation(n,r)
# print(f"Permutation of {n} and {r} is {p}")


# #combination
# def combination(n,r):
#     return permutation(n,r)*(1//factorial(r))

# c = combination(n,r)
# print(f"Combination of {n} and {r} is {c}")


#recursion
# def show(n):
#     if n==0: # base case to stop recursion
#         return #will return to the previous call
#     print(n)
#     show(n-1)
# n = int(input("Num : "))
# show(n)

#sum of natural numbers using recursion
# def sum_of_natural_numbers(n):
    # if n == 0 :
        # return 0
    # else:
        # return n + sum_of_natural_numbers(n-1)
# n = int(input("Enter a number :"))
# print(f"Sum of natural numbers till {n} is {sum_of_natural_numbers(n)}")

#factorial using recursion
# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n * factorial(n-1)

# n = int(input("Enter a number : "))
# print(f"factorial of the number {n} is {factorial(n)}.")

#recusrive function for printing all the elements in list
def printList(myList,idx=0):
    if len(myList) == idx:
        return
    elif len(myList)-1 == idx:
        print(myList[idx], end=".")
    else:
        print(myList[idx],end=", ")
    idx +=1
    printList(myList,idx)
myList = [12,34,56,78,98]
printList(myList,idx=0)