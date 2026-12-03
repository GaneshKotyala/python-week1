import sys
def main():
    x = list(input("enter: "))
    y = {"}":"{", ")":"(", "]" : "["}
    stack = []
    for i in x :
        if i in y.values():
            stack.append(i)
        elif i in y.keys() and stack and stack[-1] == y[i] :
            stack.pop(-1)
        else :
            print("not valid")
            sys.exit()
    if len(stack) == 0 :
        print("Valid")
    else :
        print("Not valid")

main()