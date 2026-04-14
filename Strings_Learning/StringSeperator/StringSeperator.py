fruits = "Banana, Apple, Cherry, Orange, Lemon"
# Split() - split the string using any seperator.

#print(fruits.split(",",1))
print(fruits.split(",",3))

#rsplit() - split the string from right side.

print(fruits.rsplit(",",2))

#splitlines() - used to split the file paths etc or lines with givne

path = "\dusitnas\SIT-Team\CommonFolderGolem\Golem_Documents"
print(path.splitlines("\\"))
