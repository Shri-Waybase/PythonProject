s1 = "Python Programming"

#length of string s1
print("Length of s1 =", len(s1))
# Char at index in string s1
print("Char in s1 at index 5=",s1[5])

#Slicing of string
'''
slicing of string meas part of string 
slicing of string is demoted in [start : end: step]

'''
# Slicing of string with step1
s2 = s1[0:8:1]
print(s2,"\n",type(s2))

#Slicing of String with step2
s3 = s1[0 : 9 : 2]
print(s3,"\n", type(s3))

# Slicing of string with step3
s4 = s1[2:15:3]
print(s4,"\n", type(s4))

