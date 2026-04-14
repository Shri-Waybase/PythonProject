from gettext import find

str = "python, scripting"
str2 = "MY NAME IS PYTHON"
# length of string
print("Length :", len(str))
# Type of str
print("Type of str :",type(str))
#slice of string
str1 = str[1:7:2]
print("Sliced str1 :", str1)
print("Original str :", str)
# split the string
print("Split string :", str.split(","))
print("Split string by char :", str.split("n"))
#Replace the char string
print("Replace string :",str.replace('p','Z'))
print("Replace string :",str.replace("P","X"))
#to Uppercase
print("Upper case str :", str.upper())
#to lower case
print("to lower case :",str2.lower())
#Capatlize each first letter - Title
print("Title form :",str.title())
#Capitalize only first char :
s3 = "india is my country"
print("Capitalize first char :",s3.capitalize() )

# Swap-case for rach char.
s4 = "InDiA"
print("Swap-case : ", s4.swapcase())

#Find method => return index of char
s5 = "Republic of India"
print("Index of char using find :", s5.find("o"))

#rfind = > search from right
print("Search from right - rfind :", s5.rfind("f"))