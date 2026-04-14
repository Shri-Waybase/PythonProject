number = (1,2,3,4,5)
# extended tuple  with * asterik
# first , middle and last element to unpack

first, *middle, last = number
print(f"First element: {first}")
print(f"Middle element: {middle}")
print(f"Last element: {last}")

print(type(first))
print(type(middle))
print(type(last))
