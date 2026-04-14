s = input("Enter a string: ")
start = int(input("Enter start index of string:"))
end = int(input("Enter end index of string:"))
step = int(input("Enter steps in the string:"))

part_st =s[start:end:step]
print(part_st)
