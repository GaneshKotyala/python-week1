def main():
    x = input("Input: ")
    if is_valid(x):
        print("Valid")
    else :
        print("Invalid")

def is_valid(s):
    if not (2 <= len(s) <= 6 ) :
        return False

    if not (s[0].isalpha() and s[1].isalpha()) :
        return False

    if not s.isalnum():
        return False

    for i in range(2,len(s)) :
        if s[i].isalpha():
            continue
        else :
            if s[i] == "0" :
                return False
            for j in range(i,len(s)) :
                if (s[j].isalpha() ):
                    return False
                else :
                    continue
            break
            
    return True

main()