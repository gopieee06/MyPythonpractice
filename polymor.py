#Method overloading 
class Complex:
    def __init__(self,real,img):
        self.real = real
        self.img = img
        
    def showNumber(self):
        print(f"{self.real} + {self.img}i")
    
    def __add__(self,other):
        newReal = self.real + other.real
        newImg = self.img + other.img
        return Complex(newReal,newImg)
        
    def __sub__(self,other):
        newReal = self.real - other.real
        newImg = self.img - other.img
        return Complex(newReal,newImg)
num1 = Complex(6,3)
num1.showNumber()
num2 = Complex(4,2)
num2.showNumber()
num3 = num1 + num2
num3.showNumber()