score = int(input("Enter a score:"))
if 100 >= score > 90:
    print("Distinction:")
elif 90 >= score > 80:
    print("A grade")
elif 80 >= score > 70:
    print("B grade")
elif 70 >= score > 60:
    print("C grade")
elif 60 >= score > 50:
    print("D grade")
elif 50 >= score > 40:
    print("E grade")
elif 40 >= score >= 35:
    print("Pass only")
else:
    print("Invalid Score")

