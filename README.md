# python-week1

> **Note:** All commits in this repository were made from my alternate GitHub account (`ganeshKotyala`).

My first week of the 4-month job-ready roadmap (Python, backend, AI). Everything here was written by me; I used AI only to explain errors and concepts.

**Week 1 goal:** get comfortable with Python and Git, build two small tools, and start daily DSA.

## Projects

| Project | What it does | Link |
|---|---|---|
| File Organizer | Sorts the files in a folder into subfolders by type (images, documents, code, and so on). Skips name collisions and reports how many files moved. | [`projects/file_organizer`](projects/file_organizer) |
| Expense Tracker (CLI) | Records expenses (`add`), shows them as a table with a total (`list`), and clears them (`clear`). Saved in a CSV file. | [`projects/expense_tracker`](projects/expense_tracker) |

Each project has its own README with usage, how it works and known limits.

## What I learned

**Python (CS50P, lectures 0 to 6)**
- Loops, functions, lists, dictionaries, sets
- `try` / `except` and input validation
- Command-line arguments with `sys.argv` and `sys.exit`
- File I/O with `open`, the `csv` module (`reader`, `DictReader`, `writer`, `DictWriter`), `pathlib`
- Using libraries (`pip install`, `requests` basics, `tabulate`, `pyfiglet`, `Pillow`, `emoji`)
- Testing with `pytest` (Pset 5: `test_bank`, `test_twttr`)

**Git and GitHub**
- `add`, `commit`, `push`, branches, pull requests, merge conflicts basics
- Fixing a wrong account/credential problem and a `403` on push

**DSA (LeetCode, daily)**
- Hashmaps and sets to turn O(n squared) into O(n)
- Two pointers, one-pass running values (Kadane's), sliding-window thinking
- Stack (valid parentheses), binary search, three-pointer merge from the back
- Method: brute force first, then optimize. Solutions are kept private; only my notes are in this repo.

## LeetCode problems this week

Grouped by the pattern each one taught me. Only the problem list and my notes are in this repo, not the solutions.

| Pattern | Problems |
|---|---|
| Hashmap / set (remember what I have seen) | #1 Two Sum, #217 Contains Duplicate, #242 Valid Anagram, #49 Group Anagrams, #387 First Unique Character, #169 Majority Element, #350 Intersection of Two Arrays II, #202 Happy Number, #771 Jewels and Stones |
| Two pointers | #125 Valid Palindrome, #344 Reverse String, #283 Move Zeroes, #11 Container With Most Water, #167 Two Sum II, #88 Merge Sorted Array |
| One pass / running value | #121 Best Time to Buy and Sell Stock, #122 Best Time to Buy and Sell Stock II, #53 Maximum Subarray, #136 Single Number, #268 Missing Number |
| Stack | #20 Valid Parentheses |
| Binary search | #704 Binary Search, #35 Search Insert Position |
| Strings and numbers | #14 Longest Common Prefix, #9 Palindrome Number, #13 Roman to Integer, #58 Length of Last Word, #66 Plus One |
| Hashmap + sorting (medium) | #347 Top K Frequent Elements |

## Mistakes that taught me the most

- Naming a file after an imported module (`emoji.py`) breaks the import.
- Windows paths: backslashes (`\f`), spaces in paths, and an invisible character in a pasted path.
- Checking `len(sys.argv)` before using `sys.argv[n]`.
- Writing a CSV header only once.
- Forgetting the empty case (empty stack, empty file, missing file).

## Folder layout

```
python-week1/
  day1_l0_l1_pset0/ ... day7/     lecture code, problem sets, small exercises
  projects/
    file_organizer/
    expense_tracker/
  notes/                          daily notes (what I learned, mistakes, remarks)
```

## What is next (Week 2)

HTTP, REST and JSON, FastAPI, SQL, and Project 1: an Expense Tracker API with a real database, a README and a live link.
