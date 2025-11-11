# parent class

class Shape:
    def area(self):
        pass           # place holder method   
 
# child clasess 1
class Circle( Shape):
    def __init__(self,radius):
        self.radius=radius  

    def area(self):
      return 3.14 * self.radius *self.radius    # Radius formula 
    
    def __str__(self):
        return f"Circle With Radius {self.radius}"
    
# Child Class 2
class Rectangle(Shape):
    def __init__(self ,width,height):
        self.width=width
        self.height=height


    def area(self):
            return self.width *self.height   #rectnagle formula 
        
    def __str__(self):
        return f"Rectangle {self.width}* {self.height}"

# Child class 3

class Triangle (Shape):
    def __init__(self,base,height):
        self.base=base
        self.height=height

    def area (self):
        return 0.5 * self.base * self.height

    def __str__(self):
        return f"Teiangle with base{self.base},Triangle with height{self.height}"


  # list of different shapes 

shapes=[
    Circle(5),
    Rectangle(4,6),
    Triangle(3,7)
    ]
# Show the loop and also show the loop of the area

for shape in shapes:
    print(shape, "Area:", shape.area())

# # Function to get total area of any shape list 

def total_area(shapes_list):
    total = 0
    for shape in shapes_list:
        total += shape.area()
    return total

print("\nTotal Area of all shapes:", total_area(shapes))
 

 
