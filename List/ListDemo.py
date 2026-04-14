from pkgutil import walk_packages

text = "This is a sample python string"
print(type(text))

words = text.split()
print(type(words))

print(words)
print(len(words))

print(words[0:4:1])
copy = words[0:6:2]

print(copy)
