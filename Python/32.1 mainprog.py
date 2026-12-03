from graphics import circle,rect
from graphics._3dgraphics import cuboid,sphere

print("RECTANGLE")
l=float(input("Enter the length:"))
b=float(input("Enter the breadth:"))
print("Area of rectangle:",rect.area(l,b))
print("Perimeter of rectangle:",rect.perimeter(l,b))

print("CIRCLE")
r=float(input("Enter the radius:"))
print("Area of circle:",circle.area(r))
print("Perimeter of circle:",circle.perimeter(r))

print("CUBOID")
l=float(input("Enter the length:"))
b=float(input("Enter the breadth:"))
h=float(input("Enter the height:"))
print("Surface Area of cuboid:",cuboid.surface_area(l,b,h))
print("Volume of cuboid:",cuboid.volume(l,b,h))

print("SPHERE")
r=float(input("Enter the radius:"))
print("Surface Area of sphere:",sphere.surface_area(r))
print("Volume of sphere:",sphere.volume(r))
