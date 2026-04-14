#Tuple is order collections of items
# It allows duplicates
#Allows heterogeneous data
#It is immutable in nature
#it is denoted by () with comma separated values.

# Empty tuple
t = ()
print(f"Empty tuple:  {t}")

t = (1,2,3,0,4)
print(t)
print(type(t))

# slicing
print(t[0:3:1])

print(t[::-1])
print(t[::-3])

# indexing
print(t[-1])

#repetation
print(t * 3 )

# concat
t1 = 1,2,3,4
t2 = 5,6
t3 = t1 + t2
print(t3)

print(id(t1))
print(id(t2))
print(id(t3))

# membership
print(5 in t2)
print(6 in t1)

# count
print(t1.count(2))
print(t2.count(0))

#Max
print(max(t1))
print(max(t3))

#Min
print(min(t3))
print(min(t1))

#sum
print(sum(t1))
print(sum(t2))

#del
#del t1[-1]
print(t1)

t4 = 1,3,2,[4,5,6,[4,5,6,7]]
print(t4[3])
print(t4[-1])

print(t4[-1][1])

#print(t4[-1][::-1])
print(t4[-1][-1][::-1])
