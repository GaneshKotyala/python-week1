import sys
count = 0
if len(sys.argv) == 2:
    try :
        with open(sys.argv[1]) as file :
            lines = file.readlines()
            for line in lines:
                if line.strip() != "" and not line.strip().startswith("#") :
                    count += 1
    except FileNotFoundError:
        sys.exit(f"{sys.argv[1]} is not found")
else :
    sys.exit("Only one argument is accepted")
print(count)