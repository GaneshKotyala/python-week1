while True:    
    try:
        x = int(input("whats x? "))
    #ValueError
    except ValueError:
       print("x must be an integer")
    else :
        print(f"x is {x}")
        break

    #NameError

