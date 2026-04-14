marks = [12,56,89,45]
print(marks)

# length
#Syntex: len(object) - to find the len of list
print(len(marks))

#slicing
#Syntax: list[start Index: Ending Index: steps]
print(marks[0:6:1])

#copy of list
copy = marks
print(copy)

copy1 = marks[:]
print(copy1)

copy1[:] = []
print(copy1)


#Concatinate - or join two lists
l1 = ["abc","def","ghi"]
l2 =[12,4,2,0]

print(l1 + l2)
print(l2 + l1)

#Repeatition using *
# Syntax: list * int value

print(l1 *2)
print(l2 * 3)

#Append -: to add the item or element at last of the list or end of the list
#Syntex :  list.append(item)

l1.append('1000')
print(l1)

l2.append(2000)
print(l2)

l2.insert(0,"Apple")
print(l2 )

l2.remove(0)
print(l2)

print("--------------")

names = ['Rohan','Shekhar','Rohit','Bhargav','Sagar','Priya']
print(names)

names.insert(3,"RAGHAV")
print(names)


