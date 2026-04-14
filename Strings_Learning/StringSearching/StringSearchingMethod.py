s ="welcome to Python world"

print("Count ->")
# count() is used to count the given letter is number of times reoccurring in the string
print(s.count('o'))
print(s.count("w"))
print(s.count("t"))
print(s.count(" "))
text ="apple babana apple "
print(text.count("apple"))

print("Find ->")
# find() is used to find the given first occurrence of the letter or
# string or substring or letter and return the index of that letter.
# if letter is found then it will return the -1 as index
print(s.find('P'))
print(s.find("w"))
print(s.find('g'))

#rfind() is used to find the string from the right side.
print("rfind ->")

print("Hello World".rfind("o"))

# Index() is like rfind but gives an error id not found
# Return index of char

print("Hello World".index('r'))

#rindex()

print("Hello Word".rindex("W"))


