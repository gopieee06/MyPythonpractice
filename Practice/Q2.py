class Employee:
    def __init__(self,role,dep,sal):
        self.role = role
        self.dep = dep
        self.sal = sal
    def showDetails(self):
        print("Role:",self.role)
        print("Department:",self.dep)
        print("Salary:",self.sal)
class Engineer(Employee):
    def __init__(self,name,age):
        self.name = name
        self.age = age
        print("Name:",self.name)
        print("Age:",self.age)
        super().__init__("Engineer","IT",50000)
#creating object of Employee class
# emp1 = Employee("Mannager","HR",100000)
# emp1.showDetails()
eng1 = Engineer("John",25)
eng1.showDetails()