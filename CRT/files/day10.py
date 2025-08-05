# #area of a circle using classes and objects
# class Cicle():
#     def __init__(self,radius):
#         self.radius = radius
#     def area(self):
#         return 3.14 * self.radius * self.radius
#     def perimeter(self):
#         return (22/7) * 2 * self.radius
#     def dispaly(self):
#         print(f"Area of Circle with radius {c1.radius} is {c1.area()}.")
#         print(f"Perimeter of Circle with radius {c1.radius} is {c1.perimeter()}")
    
# c1 = Cicle(3)
# c1.dispaly()
# # print(f"Area of Circle with radius {c1.radius} is {c1.area()}.")
# # print(f"Perimeter of Circle with radius {c1.radius} is {c1.perimeter()}")


# class Student():
#     @staticmethod
#     def teacher():
#         print("Gopi Anem")
        
# s1 = Student()
# s1.teacher()

# class Student():
#     # @staticmethod
#     def teacher(self,name):
#         self.name = name
#         print("Gopi Anem")
        
# s1 = Student()
# s1.name("Reddy")




#banck account
# class BankAccount:
#     def __init__(self, account_number, acc_holder, acc_bal=0):
#         self.account_number = account_number
#         self.acc_holder = acc_holder
#         self.acc_bal= acc_bal
#     def debit(self,amount):
#         if (0 < amount <= self.acc_bal):
#             self.acc_bal -= amount  
#             print(f"amont {amount} debited.")
#         else:
#             print("Insufficient Funds!")
#             exit()
#     def credit(self,amount):
#         if (amount > 0):
#             self.acc_bal += amount
#         else:
#             print("Invalid deposite!")
#             exit()
#         print(f"amont {amount} credited.")
#     def getbalance(self):
#         print(f"amount remaining is {self.acc_bal}.")

# acc1 = BankAccount(2764784,"Gopi Anem",10000)
# acc1.debit(999)
# acc1.getbalance()
# acc1.credit(10001)
# acc1.getbalance()
# user = input("Enter Yes to continue and no to stop :").lower()
# if user == "yes":
#     option = input("Enter the option").lower()
#     if option == "D":
        