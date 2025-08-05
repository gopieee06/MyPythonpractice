class Circle:
    def __init__(self,radius):
        self.radius = radius
    
    def area(self):
        return 3.14 * self.radius * self.radius

    def perimeter(self):
        return 2 * 3.14 * self.radius

n=int(input("Enter the radius of the circle: "))
c1 = Circle(n)
print("area of a circle with radius 5 is",c1.area())
print("perimeter of a cirlce with radius 5 is",c1.perimeter)