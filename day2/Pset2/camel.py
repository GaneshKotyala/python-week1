x = input("camelCase: ")
y=""
for i in x:
    if i.isupper():
        y = y + ("_"+i.lower())
    else :
        y = y + i

print("snake_case : " + y)