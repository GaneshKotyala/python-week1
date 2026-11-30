x = 50

while x > 0 :
    print("Amount due: ",x)
    y = int(input("insert coin : "))
    if y in [50,25,10,5] :
        x = x - y
       
    else :
        continue

print("Change owned: " , -1*x)