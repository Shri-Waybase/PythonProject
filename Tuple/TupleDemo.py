from traceback import print_tb

t = (1,2,3,4,5)
#len()
print(len(t))

#type()
print(type(t))

#slicing of tuple
print(t[0:2:1])
#concat
t1 = 11,22,33,44
t2 = (55,66)
print(t1+ t2)

#repetation
print(t2 * 3)
#print(t2 * (-2))

#membership
print (55 in t2)
print(100 in t1)

#count
print(t1.count(33))

#index
print(t1.index(33))
#min()

t3 = t1 + t2
print(t3)
# min

print(f"Smallest number: {min(t3)}")
print(f"Largest number: {max(t3)}")
print(f"Sum/ Total number: {sum(t3)}")


#Packing of tuples:

fruits = ("mango","apple","Kiwi","banana")   #explicit packing by using paranthesis
num = 1,2,3,4   # implicit paranthesis

# in both the cases the tuple is created.

#unpacking of tuple:
# process of assingin the indvidla values of tuple to respective variables.
color = ("Red","Blue","Yellow")
x , y , z = color   # unpacking of tuples, assigning the tuple values to varibles
print(x)
print(y)
print(z)