def main():
    while True:
        try:
            x, y = input("Fraction: ").split("/")
            x = int(x)
            y = int(y)
            percent = round(x / y * 100)    # ZeroDivisionError if y == 0
        except (ValueError, ZeroDivisionError):
            continue                        # ask again

        if x > y:                           # not a valid fraction
            continue

        if percent <= 1:
            print("E")
        elif percent >= 99:
            print("F")
        else:
            print(f"{percent}%")
        break

main()