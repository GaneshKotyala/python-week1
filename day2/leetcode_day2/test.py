def groupAnagrams(strs):

    obj = {}

    for i in strs :
        key = "".join(sorted(i))

        if key in obj:
            obj[key].append(i)
        else :
            obj[key] = [i]


    print("[", end="")
    for key in obj :
        print(obj[key], end=",")
    print("]")
    print(obj.values())
    print(obj.keys())
    print(obj.items())
    print(list(obj.values()))
        
groupAnagrams(["eat","tea","tan","ate","nat","bat"])