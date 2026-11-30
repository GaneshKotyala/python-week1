print("What is the Answer to the Great Question of Life, the Universe, and Everything?")

x = input("Enter your answer: ")

if x == "42" or x.lower().replace(" ", "-") == "forty-two":
    print("Yes")
else :
    print("No")