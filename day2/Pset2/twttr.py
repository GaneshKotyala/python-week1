x = input("Input: ")
y = ""
for i in x:
    if i.lower() in ["a","e","i","o","u"] :
        continue
    else :
        y = y + i

print("Output: " + y)