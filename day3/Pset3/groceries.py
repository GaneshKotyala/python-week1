x = {}


while True:
    try :
        y = input().upper()
        if y in x:
            x[y] += 1
        else :
            x[y] = 1
    except EOFError:
        break

y = sorted(x.keys())

for i in y:
    print(x[i],i)
