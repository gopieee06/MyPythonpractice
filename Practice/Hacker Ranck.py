##List Comprehensions
# x = int(input())
# y = int(input())
# z = int(input())
# n = int(input())
# myList = []
# for i in range(x+1):
    # for j in range(y+1):
        # for k in range(z+1):
            # if i + j + k != n:
                # myList.append([i,j,k])
# print(myList)


##runner up score
# if __name__ == '__main__':
#     n = int(input())
#     arr = list(map(int, input().split()))
#     unique_list = set(arr)
#     scores_unique_list = sorted(list(unique_list),reverse = True)
#     if len(scores_unique_list) >= 2:
#         runner_up_score = scores_unique_list[1]
#     print(runner_up_score)


# Nested Lists lowest score
# This code finds the lowest score among students and prints it.
# if __name__ == '__main__':
#     myList = []
#     n = int(input("Enter number of students: "))
#     for i in range(n):
#         name = input("Enter name: ")
#         score = float(input("score: "))
#         myList.append([name,score])
#     person = ""
#     min = myList[0][1]
#     for i in range(len(myList)):
#         if myList[i][1] <= min:
#             min = myList[i][1]
#             person = myList[i][0]
#     print("person with lowest score:", person)
#     print("Lowest score:", min)



#muatate strings
# def mutate_string(string, position, character):
    # myStr = string[:position] + character + string[position+1:]
    # return myStr

# if __name__ == '__main__':
    # s = input()
    # i, c = input().split()
    # s_new = mutate_string(s, int(i), c)
    # print(s_new)


## Find a string in another string
# This code counts the number of occurrences of a substring in a string.
# def count_substring(string, sub_string):
    # count = 0
    # for i in range(len(string)):
        # if string[i:i+len(sub_string)] == sub_string:
            # count+=1
    # return count

# if __name__ == '__main__':
    # string = input().strip()
    # sub_string = input().strip()
    
    # count = count_substring(string, sub_string)
    # print(count)

# prin"t("Hel"lo2324World".isalnum())


#checking if a string is alphanumeric,alphabetic, numeric, decimal, digit, lower, upper
s= "qA2"
for i in s:
    print(i.isalnum())  # True if the string is alphanumeric
    print(i.isalpha())  # True if the string is alphabetic
    print(i.isnumeric())  # True if the string is numeric
    print(i.isdecimal())  # True if the string is decimal
    print(i.isdigit())  # True if the string is a digit
    print(i.islower())  # True if the string is in lowercase
    print(i.isupper())  # True if the string is in upperca