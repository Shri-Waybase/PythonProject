from tokenize import String

print("To check Identity operator:")
a = str(input("Enter a value of first variable:"))
b = str(input("Enter a value of second variable:"))
if a is b:
    print("Same")
else:
    print("different")

print(id(a))
print(id(b))