# Expense Tracker (CLI)

A small command-line tool to record your spending and see it in a table. Data is saved in a CSV file next to the script, so it is still there the next time you open the terminal.

## Example

```
> py expense_tracker.py add tea 20.5
> py expense_tracker.py add lunch 120
> py expense_tracker.py list
+------------+--------+----------+
| date       | item   |   amount |
+============+========+==========+
| 2026-12-05 | tea    |     20.5 |
+------------+--------+----------+
| 2026-12-05 | lunch  |      120 |
+------------+--------+----------+
Total is 140.50.
```

## Setup

1. Install Python 3.
2. Install the one dependency:

```
pip install tabulate
```

## Usage

| Command | What it does |
|---|---|
| `py expense_tracker.py add <item> <amount>` | Adds an expense. The date is filled in automatically with today's date. |
| `py expense_tracker.py list` | Shows all expenses in a table with the total. |
| `py expense_tracker.py clear` | Deletes all expenses after asking `y/n`. |

If the item name has spaces, put it in quotes: `py expense_tracker.py add "bus ticket" 35`.

## How it works

- Expenses are stored in `expenses.csv` (columns: `date`, `item`, `amount`), in the same folder as the script.
- `add` checks the amount is a number greater than 0, then appends one row with `csv.DictWriter`. The header is written only when the file is new.
- `list` reads the file with `csv.DictReader`, prints it with `tabulate`, and adds up the amounts.
- `clear` asks for confirmation, then deletes the file with `Path.unlink()`.

## Known limits

- You cannot edit or delete a single expense, only clear everything.
- No categories or monthly totals yet.
- Amounts are plain numbers with no currency symbol.

## Ideas for later

- Categories and a summary per category.
- Filter by date or month.
- Delete one expense by number.
- Turn it into a FastAPI backend with a database (that is Project 1 for Week 2).
