# Day 7 Notes - Saturday 5 Dec 2026

End of Week 1. Quiet but productive day: finished Problem Set 5 (the short version), built the whole CLI expense tracker, wrote two READMEs, tidied the repo, and did 6 LeetCode problems. Ended early because of nausea, which is the right call.

## What I did

| Block | Done |
|---|---|
| Figlet (Fri night) | Fixed `"--font"` and the `if/elif/else` chain, committed |
| Pset 5 | `test_bank` and `test_twttr` only (skipped `test_plates`, `test_fuel` on purpose) |
| Expense tracker | `add`, `list`, `clear` all working, saved in `expenses.csv` |
| READMEs | Expense tracker and file organizer, each in its own folder |
| Repo tidy | Renamed folders to lowercase / snake_case |
| LeetCode | #704 redo, #66, #13, #58, #347, #122 |

## New things I learned

- `csv.DictWriter`: write the header only when the file is new. Check `Path.is_file()` **before** opening in `"a"` mode, because opening creates the file.
- Use one `Path(__file__).parent / "expenses.csv"` for both the check and the open, so the tool works from any folder.
- `Path.unlink()` deletes a file; `missing_ok=True` skips the error but also hides the "nothing to delete" case.
- Check `len(sys.argv)` **before** reading `sys.argv[n]`, or short commands crash with `IndexError`.
- `sorted(d, key=d.get, reverse=True)` sorts the keys of a dict by their values. `d.get` has no brackets because I pass the function, not call it.
- Windows renames that only change case need two `git mv` steps.

## LeetCode today

| # | Problem | Idea |
|---|---|---|
| 704 | Binary Search (redo) | `left <= right`, `mid +/- 1`, clean first time |
| 66 | Plus One | Walk from the back; 9 becomes 0; insert 1 if all were 9 |
| 13 | Roman to Integer | Right to left; subtract when smaller than the next symbol |
| 58 | Length of Last Word | `s.split()[-1]` splits on any whitespace and ignores the ends |
| 347 | Top K Frequent (medium) | Count with a dict, sort keys by count, slice `[:k]` |
| 122 | Best Time to Buy and Sell Stock II | Do not simulate buy and sell. Sum every positive rise between neighbouring days, one pass |

Notes only on GitHub, not the solutions.

## Mistakes today

| Mistake | Fix |
|---|---|
| `writeheader()` ran on every add (duplicate headers) | Write header only if the file did not exist |
| `isnumeric()` rejects `20.5` | `try: float(...)` / `except ValueError` |
| `float(sys.argv[3])` before the length check | Check argument count first, per command |
| Checked one path, wrote to another | One `Path` object for both |
| `len(sys.argv[1])` instead of `len(sys.argv)` | The first is the length of the word, the second is the number of arguments |
| `add` branch never called `add_expense` and never checked the word `add` | Check the command word, then validate, then call |
| Named a function and a list `list` (shadowing) | `list_expenses`, `rows` |
| Miscounted problems and mistook a redo | Keep the list of problems in the notes as I go |

## Pattern I keep repeating

I get the idea right but forget the edge: empty stack, empty file, missing file, short argument list. Before I paste code, I should run **empty, one item, wrong type, missing argument**.

## Overthinking note (#122)

I modelled it like a person: buy, hold, sell, with `bought` and `B_price` to remember state. It crashed on the last day and gave 2 instead of 4 on `[1,2,3,4,5]`. The real answer was one loop: add each day-to-day rise. Signal to stop and simplify: three variables just to remember things. Ask first: "what is the smallest thing I can compute from neighbouring items?"

## Remarks

- Skipping `test_plates` and `test_fuel` was a fair call. I know the idea; I will write real tests in Week 3 for my API.
- Redo of #20 was skipped today because I redid it on Day 5. Do one more later in the week if the empty-stack bug shows up again.
- Handwritten diary: do it for the whole week, this evening or tomorrow.

## Still confusing / to revisit

- Recursion vs loop: #66 worked recursively, but the loop is the usual shape. Practise the loop version.
- #347 can be solved faster than O(n log n) with bucket sort or a heap. Look at it after I learn heaps.

## Tomorrow (Sunday 6 Dec) - Week 2 starts

- Push everything from today if I haven't.
- Lecture 8 (OOP), plus Lecture 7 (regex) if not done.
- First HTTP / `requests` call.
- 3 LeetCode problems (hashmap review).
- Full plan: `Week2_Schedule.pdf`.