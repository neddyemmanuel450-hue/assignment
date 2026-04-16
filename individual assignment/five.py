import math
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

def process_shape(shape):


    print("The area of this shape is:", shape.area())

my_circle = Circle(5)
my_rectangle = Rectangle(4, 6)

process_shape(my_circle)
process_shape(my_rectangle)