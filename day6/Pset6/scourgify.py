import csv
import sys
# testing lines.py




if len(sys.argv) == 3 :
    try :
        with open(sys.argv[1]) as file , open(sys.argv[2], "w", newline="") as file2 :
            reader = csv.DictReader(file)
            writer = csv.DictWriter(file2, fieldnames=["first", "last", "house"])
            writer.writeheader()
            for row in reader:
                n = row["name"].split(",")
                first = n[1].strip()
                last = n[0].strip()
                house = row["house"]
                writer.writerow({"first" : first, "last" : last, "house" : house})
    except FileNotFoundError:
        sys.exit(f"Could not read {sys.argv[1]}")
else :
    sys.exit("two arguments are expected reading file and writing file like :\npy scourgify.py reader.csv writer.csv ")