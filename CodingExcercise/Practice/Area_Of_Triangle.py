"""
Area of triangle ( perimeter) = a + b + c / 2

Area = Square_root_of(s(s-a)(s-b)(s-c))

"""

import math as m

a = float(input("Enter first side:"))
b = float(input("Enter second side:"))
c = float(input("Enter third side:"))
s = (a+b+c)/2
print("Perimeter of Triangle: ", s)
area_triangle = (s*(s-a)*(s-b)*(s-c))**0.5
print("Area of triangle: ", area_triangle)
user_Sqrt = m.sqrt((s*(s-a)*(s-b)*(s-c)))
print("Suare_Root_Function: ", user_Sqrt)
