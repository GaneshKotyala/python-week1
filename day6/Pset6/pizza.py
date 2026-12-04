import csv
import tabulate
import sys
list1 = []
if len(sys.argv) != 2:
    sys.exit("Too few command-line arguments" if len(sys.argv) < 2 else "Too many command-line arguments")
if not sys.argv[1].endswith(".csv"):
    sys.exit("Not a CSV file")
try:
    with open(sys.argv[1]) as file:
        lines = csv.reader(file)
        for line in lines:
            list1.append(line)
    headers = list1[0]
    print(tabulate.tabulate(list1[1:], headers, tablefmt="grid"))
except FileNotFoundError:
    sys.exit("File does not exist")

