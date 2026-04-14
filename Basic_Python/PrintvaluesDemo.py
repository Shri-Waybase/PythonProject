name = "Python"
year = 2026

#First Way
# this is the first way to print the variable and its values.
# Using comma separation
print("Name :", name,"Year:",year)

# this is the second method of printing vaibles and its values.
# using + operator
# Second Way
print("name: "+name +" year: "+str(year)) # this gives error because years is a integer value, so only string cabe concated hence here we need to conver it to str and then concat

# third way.
print("name: {} year: {}".format(name,year))

#Fourth way to print
print("name: {1} year: {0}".format(name,year))

#fifth way to print
print("name :{x} year:{y}".format(x=name,y=year))

#sixth way
print(f"name: {name} year:{year}")
