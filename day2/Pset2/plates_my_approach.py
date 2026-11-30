def main() :
    y = input("Plate: ")
    if is_valid(y) :
        print("Valid")
    else :
        print("Invalid")

def is_valid(s):
    j = 0
    s_set = set(s)

    for x in s_set :
        if x.isalnum() :
            continue
        else :
            return False

    if 1 < len(s) <= 6 :
        if s[0].isalpha() and s[1].isalpha():
            for i in range(2,len(s)) :
                if s[i].isalpha() :
                    continue
                else :
                    j = i
                    for k in range(j,len(s)) :
                        if s[k].isalpha() or s[k] == "0" :
                            return False
                        else : 
                            continue 
                    break 
            
            return True
        else :
            return False
    else :
        return False

main()