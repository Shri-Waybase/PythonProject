# Using for loop find total , max , min element from the list.
# total:
# using  sum using total var logic:
numbers = [0,1,2,3,3,5]
"""
total = 0
for i in numbers:
    total = total + i
#print(i)
print(total)
"""

# print total or sum using method
"""
total = sum(numbers)
print(f"sum of numbers is {total}")
"""
#To find the highest number from the list
#numbers = [0,1,2,3,3,5]
"""
highest = numbers[0]
for num in numbers:
    if highest < num:
        highest = num
print(highest)
"""

# highest using max function
"""
print(max(numbers))
"""

# find the lowest number using min fun
"""
print(min(numbers))
"""
#numbers = [0,1,2,3,3,5]
lowest = numbers[0]
for num in numbers:
    if lowest > num:
        lowest = numbers
print(lowest)

# this is all about for loop
