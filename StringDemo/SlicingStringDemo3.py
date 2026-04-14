st = "Republic of india"
print("Slice of string: ", st[1:14:2])

# find length of string
print("length of string: ", len(st))
# Type of string
print("Type of string: ", type(st))

#char at index in string
print("Char at :", st[0])
print("Char at :", st[13])

# print string using for loop
for i in st:
    print(i, end="")
print("=====")
if "P" in st:
    print("Yes")
else:
    print("No")

