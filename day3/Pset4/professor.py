import random

def main():
    x = get_level()

    count = 0
    fault = 0
    score = 0
    while count < 10 :
        if fault == 0:
            y = generate_integer(x)
            z = generate_integer(x)
            sum = y + z

            print(y,"+",z,"=", end=" ")
            a = read_int()
            if sum == a :
                count += 1
                score += 1
            else :
                fault += 1
                print("EEE")
        else :
            if fault < 3:
                print(y,"+",z,"=", end=" ")
                a = read_int()
                if sum == a :
                    count += 1
                    fault = 0
                    score += 1
                else :
                    fault += 1
                    print("EEE")
            else :
                print(y,"+",z,"=",sum)
                fault = 0
                count += 1
    print("Score:",score )

def get_level():
    while True :
        try :
            l = int(input("Level: "))
            if 1 <= l <= 3 :
                return l
        except ValueError:
            pass

def generate_integer(level) :
    while True :
        if level == 1:
            return random.randint(1,9)
        elif level == 2:
            return random.randint(10,99)
        elif level == 3:
            return random.randint(100,999)
        else : 
            continue

def read_int():
    while True : 
        try:
            return int(input())
        except ValueError:
            pass


if __name__ == "__main__":
    main()