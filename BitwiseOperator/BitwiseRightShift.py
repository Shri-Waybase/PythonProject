a = int(input("Enter a number: "))
b = int(input("Enter rightshift number:"))

ans = a >> b

print("RightShift: ", ans)

print("right and left shift: ",(a << b)>>b << b)