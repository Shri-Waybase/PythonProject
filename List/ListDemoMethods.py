from Strings_Learning.StringSeperator.StringSeperator import fruits

numbers = [10,23,45,67,43,4]
# len() to find length
print(len(numbers))
print(numbers)
# append() - to add the item at the end of the list
#print(numbers.append(100))

numbers.append(100)
print(numbers)

#Insert() to insert the element in the list
# cas insert element at the end with multiple values

numbers.insert(3,200)
print(numbers)

# Extend() - to add the another list to current list
# Multiple items can be added

flower = ['Rose','Cauli','Rasmerry']
fruit = ['Mango','Banana','Apple']
# one way is to concantinate

print(flower + fruit)
#extend()

flower.extend(fruit)
print(flower)

#del
del flower[0]
print(flower)

#remove to remove specific element
flower.remove("Mango")
print(flower)

#pop element to remove with index
flower.pop(2) # removes element from position
print(flower)

flower.pop() # removes element from last i.e. -1 position
print(flower)
