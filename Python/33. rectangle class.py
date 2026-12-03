class rect:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth

    def area(self):
        return self.length*self.breadth

    def perimeter(self):
        return 2*(self.length+self.breadth)


print("Rectangle 1:")
l1 = float(input("Enter length: "))
b1 = float(input("Enter breadth: "))
r1 = rect(l1, b1)

print("\nRectangle 2:")
l2 = float(input("Enter length: "))
b2 = float(input("Enter breadth: "))
r2 = rect(l2, b2)

print("\nRectangle 1")
print("Area :", r1.area())
print("Perimeter :", r1.perimeter())

print("\nRectangle 2")
print("Area :", r2.area())
print("Perimeter :", r2.perimeter())

if r1.area()>r2.area():
    print("\nRectangle 1 has greater area")
elif r1.area()<r2.area():
    print("\nRectangle 2 has greater area")
else:
    print("\nBoth rectangle has equal area")
