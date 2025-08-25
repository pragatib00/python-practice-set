#program to create a rectangle class and calculate the area and perimeter

class Rectangle:
    def __init__(self, length, breadth):
        self.length=length
        self.breadth=breadth
    
    def calculate_area(self):
        area = self.length * self.breadth
        print(f"The area of the given rectangle is: {area} square m")
    
    def calculate_perimeter(self):
        perimeter = 2 * (self.length + self.breadth)
        print(f"The perimeter of the given rectangle is: {perimeter} m")


l = int(input("Enter the length of rectangle: "))
b= int(input("Enter the breadth of the rectangle: "))


r1 = Rectangle(l,b)

r1.calculate_area()
r1.calculate_perimeter()