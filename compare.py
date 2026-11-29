x = int(input("Enter your marks out of 100: "))
y = int(input("Enter attendance percentage: "))

if (y >= 75):
    if (x >= 90):
        print("Grade: A")
    elif (x >= 80):
        print("Grade: B")
    elif (x >= 70):
        print("Grade: C")
    elif (x >= 60):
        print("Grade: D")
    else:
        print("Grade: F")
elif(y<75 and y>=65):
    if (x >= 90):
        print("Grade: B")
    elif (x >= 80):
        print("Grade: C")
    elif (x >= 70):
        print("Grade: D")
    else:
        print("Grade: F")
else:
    print("Grade: F")