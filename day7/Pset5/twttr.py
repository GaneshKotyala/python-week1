def main() :
    x = input("Input: ")
    y = shorten(x)
    print("Output:", y)

def shorten(x) :
    y = ""
    for i in x:
        if i.lower() in ["a","e","i","o","u"] :
            continue
        else :
            y = y + i

    return y

if __name__ == "__main__" :
    main()