x = int(input("Enter a number: "))
y = int(input("Enter another number: "))
ope = input("Enter an operator (+, -, *, /): ")




if (ope == "+"):
    result = x+y
    print("The result of", x, "+", y, "is:", result)
elif (ope == "-"):
    result = x - y
    print("The result of", x, "-", y, "is:", result)
elif (ope == "*"):
    result = x * y
    print("The result of", x, "*", y, "is:", result)
elif (ope == "/"):
    result = x / y
    print("The result of", x, "/", y, "is:", result)