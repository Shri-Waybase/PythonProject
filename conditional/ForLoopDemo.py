"""
for i in [1,2,3,4,5]:
    print(i)

"""
"""
for i in range (1,6):
    print(i)
    """
"""
#Sysntax of for loop:
# for iterator in intem(str,list,dict,tuple,set)
    stmt1
    stmr2
    """
"""
list1 = [12,234,5,5,7,7]
print(list1)

for i in list1:
    print(i)
"""
"""
set1 ={12,3,2,1,3,2,4,5,66,4}
for i in set1:
    print(i)
"""
"""
for i in range(0,10):
    print(i)
    
    """
# print add numbers using for loop and range function
"""
for i in range(1,11,2):
    print(i)
"""
"""
# display even numbers uing for loop.
for i in range(2,10,2):
    print(i)
"""

# print list using for loop
"""
fruits = ["mango","apple","banana"]
print(fruits)

for i in fruits:
    print(i)
"""
# print valuses in tuples
"""
t = (12,23,4,34,5)
for i in t:
    print(i)
"""

# print values from set using for loop
"""set1 = {1,2,3,4,3,2,2,1,2}

for i in set1:
    print(i)
"""

#print string using for loop
"""
name = "Python"
print(name)

for i in name:
    print(i)
    """

#print disct using for loop:

student = {"name":"john doe","marks":34,"grade":'pass'}
print(student)
#print
for i in student:
    print(i)    # only print keys
# another way to print keys using for loop
for i in student.keys():
    print(i)
# print values
for i in student.values():
    print(i)

# print values with keys
for i in student.items():
    print(i)
# lets say , I want to print keys and values

for i,j in student.items():
    print(f"{i} => {j}")