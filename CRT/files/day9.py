# class student():
#     name  = "Gopi Anem"
#     def Hello(self):
#         print("Hello")

# s1 = student()
# print(s1.name)

# s1.Hello()

# class Student:
#     name = "Gopi"       #Class Data
#     def __init__(Self,age):
#         print("Student object is created")  #created by default when object is created
#         Self.age = age
#     #hello method is created
#     def Hello(self):
#         print("Hello")

# #Object created
# s1 = Student(30)  #creating constructor
# print(s1.name)
# print(s1.age)  #accessing data from constructor
# s1.Hello()  #calling method


# class Student:    
#     def __init__(self,name):
#         self.name = name
#         print("Student object is created") 

#     def Hello(self):
#         print("Hello")
              
# s1 = Student("Gopi") 
# print(s1.name)
# s2 = Student("Anem")
# print(s2.name)



#practice qution which takes marks of a student and print average
# class Student:
    # def __init__(self,sub1,sub2,sub3,marks1,marks2,marks3):
        # self.sub1 = sub1
        # self.sub2 = sub2
        # self.sub3 = sub3
        # self.marks1 = marks1
        # self.marks2 = marks2
        # self.marks3 = marks3
    # def average(self):
        # avg = (self.marks1 + self.marks2 + self.marks3 ) // 3
        # return avg
# 
# s1 = Student("Java","Python","C",97,89)
# print(f"Average marks of {s1.sub1},{s1.sub2} and {s1.sub3} is {s1.average()}.")


# class Student:
#     def __init__(self,sub,marks):
#         self.sub = sub
#         self.marks = marks
#     def average(self):
#         avg = 0
#         for i in range(len(self.marks)):
#             avg += (self.marks[i]) // len(self.marks)
#         return avg

# sub = list(map(str,input("Enter subject: ").split(",")))
# marks = list(map(int,input("Enter marks: ").split(",")))
# s1 = Student(sub,marks)
# print(f"Average marks of{(s1.sub)} is {s1.average()}.")
