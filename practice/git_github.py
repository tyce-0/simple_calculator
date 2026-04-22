class Area:
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth # Corrected: should be self.breadth


    def calculate_area(self):
        return self.length * self.breadth

    def calculate_perimeter(self):
        return 2 *(self.length + self.breadth) # Corrected: perimeter is 2*(l+b)




#EXAMPLE
rectangle = Area(5,3)
print('Area of the rectangle', rectangle.calculate_area())
print('perimeter of the rectangle',rectangle.calculate_perimeter())
 