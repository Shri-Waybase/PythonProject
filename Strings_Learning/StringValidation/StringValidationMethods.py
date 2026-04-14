# isalnum() - this is user to check the alphanumeric char.
# usually username is checked.

user = "User1234"
print(user.isalnum()) # return boolean value True / False.
user1 ='76575657'
print(user1.isalnum())

# isalpha() - to check whether the given string is alpha
print(user.isalpha())
print(user1.isalpha())
#isascci - to the ch whether ascci value.
print('abc'.isascii())
print(user.isascii())
print('test23434'.isascii())

#isdeciml () - to check if ecimal

num = '12.39'
num2 = '123'
print(num.isdigit()) # false
print(num.isdecimal()) # False

print(num2.isdigit())

print('12345'.isnumeric())

text = "python"
print("islower() =",text.islower())

print("isupper() =",text.isupper())

print(" ".isspace())

print("Hello World".istitle())
print("text_1".isidentifier())

print(text.isprintable())
