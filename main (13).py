print("Prince Kumar")

m = int(input("Enter your marks = "))

if (m < 0 or m > 100):
    print("Invalid marks")
elif (m >= 90):
    print("A++")
elif (m >= 70):
    print("A")
elif (m >= 50):
    print("B")
elif (m >= 30):
    print("C")
else:
    print("Fail")
