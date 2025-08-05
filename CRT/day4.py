# myTup = ("C","D","A","A","B","B","A")
# target = "A"
# print(myTup.count("A"))
# myList = list(myTup)
# myList.sort()
# print(myList)
# # method for soting as list, easy way
# print(sorted(myTup))

# sets method 
# s1 = {1,2,3,4,4,3,3,5}
# s1.add(6)
# s1.pop()
# s1.remove(3)
# s1.clear()
# print(s1)


#union and intersection operations 
# myset1 = {1,2,3,4,3,4}
# myset2 = {2,5,6,3,4}
# AUB = myset1.union(myset2)
# print(AUB)
# myset2.difference(myset1)
# print(myset2)

##practice quetion on sets
# set1 = {"python", "java", "c++", "c", "javascript","python", "java","c"}
# print(len(set1))

# tex1 = "Python is a great programming language"
# tex2 = "Meny developers love python language"

# myset1 = set(tex1.lower().split())
# myset2 = set(tex2.lower().split())

# #intersection of two sets
# AUB = myset1.union(myset2)
# print(AUB)

# #unique words in both sentences
# unique1 = myset1.difference(myset2)
# print(unique1)

# #unique words in both texts
# unique2 = myset2.difference(myset1)  
# uniqueWords = unique2.union(unique1)
# print(uniqueWords)

# # #join the unique words into a single string
# # a = " ".join(uniqueWords)
# # print(a)

