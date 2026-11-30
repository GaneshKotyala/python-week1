x = input("Greeting : ")
y = ""
i = 0
for _ in x:
    if i < 5:
        y = y + _
        i += 1
    else :
        break
if y.lower() == "hello":
    print("$0")
elif y[0].lower() == "h":
    print("$20")
else:
    print("$100")  