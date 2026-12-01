import random
while True :
    try:
        x = int(input("Level: "))
        g = random.randint(1,x)

        y = int(input("Guess: "))
        if g == y :
            print("Just right!")
        elif y >= g :
            print("Too large!")
        else :
            print("Too small")
        break
    except :
        pass