#An expense record should have these main feilds - on what, how much, when ie date, item, amount
#the commands are add, list, clear
#the expenses are saved in a csv file names expenses.csv
import csv
import datetime
import sys
from pathlib import Path
from tabulate import tabulate

save = Path(__file__).parent / "expenses.csv"
t = save.is_file()
def add_expense(i,a) :
    with open(save, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "item", "amount"])
        if not t:
            writer.writeheader()
        writer.writerow({"date" : datetime.date.today(), "item" : i, "amount" : a})

def list_expenses() :
    if  t :
        l  = []
        total = 0
        with open(save) as file :
            reader = csv.DictReader(file)
            for line in reader :
                l.append(line)
                total += float(line["amount"])
            print(tabulate(l, headers  = "keys", tablefmt="grid"))        
        print(f"Total is {total}.")
    else :
        sys.exit("No expenses Recorded")

def clear_expenses() :
    if input("Delete all expenses? (y/n): ") == "y" :
        save.unlink(missing_ok=True)    
        print("Deleted")   
    else :
        sys.exit("Expenses are not deleted")   
   
if len(sys.argv) == 4 and sys.argv[3] and sys.argv[1] ==  "add":
    try :
        o = float(sys.argv[3])
        if not o > 0 :
            sys.exit("amount should be greater than 0")
        add_expense(sys.argv[2], sys.argv[3])
    except ValueError:
        sys.exit("amount should be a number")     
elif len(sys.argv) == 2 and sys.argv[1] == "list":
        list_expenses()
elif len(sys.argv) == 2 and sys.argv[1] == "clear":
        clear_expenses()      
else :
    sys.exit("Usage : python expense_tracker.py operation(add/list/clear) item_name amount")

