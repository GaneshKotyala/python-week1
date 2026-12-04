# Notes: Day 6 (Fri 4 Dec 2026)

## Progress today
- LeetCode: #88 Merge Sorted Array (sorted version, then three pointers from the back), #350 Intersection of Two Arrays II, #202 Happy Number, #53 Maximum Subarray (cold redo), #771 Jewels and Stones.
- CS50P Lecture 6 (File I/O, CSV, Pillow) done. Cheat sheet saved.
- Problem Set 6 done: Scourgify, Lines of Code, Pizza Py. (CS50 P-Shirt skipped, optional.)
- File organizer: made improvements on a branch `improve-organizer` and merged the pull request on GitHub (usage check, folder check, hidden-character fix, moved count, collision check). First full branch, commit, push, PR, merge cycle.
- Not done, moved to tomorrow: Figlet, Problem Set 5, handwritten recap, CLI expense tracker, Lecture 8 (OOP).

## DSA patterns
| Problem | Idea |
|---|---|
| #88 Merge Sorted Array | Easy version: `nums1[:] = sorted(nums1[:m] + nums2)`. Best version: three pointers `i = m-1`, `j = n-1`, `k = m+n-1`. Fill `nums1` from the back so no unread number is overwritten. Loop while both `i >= 0` and `j >= 0`, then copy any leftover from `nums2`. |
| #350 Intersection of Two Arrays II | Count `nums1` in a dict. For each number in `nums2`, if its count is above 0, add it to the result and subtract 1. Handles duplicates. |
| #202 Happy Number | Sum of the squares of the digits (`% 10` and `// 10`). A set of numbers already seen detects a cycle. |
| #53 Maximum Subarray (redo) | `current = max(num, current + num)`, `best = max(best, current)`. Done cold. |
| #771 Jewels and Stones | Put the jewels in a set, count stones that are in it. |

## Python ideas learned today
- **A name is a label, not the list.** `nums1 = [...]` inside a function moves the local label onto a new list, and the caller's list is unchanged. `nums1[:] = [...]` changes the contents in place. Same rule as Move Zeroes and Reverse String.
- **Slices stop before the end index.** `nums1[:m]` is the first `m` elements. `nums1[:m+1]` takes one extra.
- `dict.get(key, default)` avoids a `KeyError`. Counting: `d[k] = d.get(k, 0) + 1`.

## File I/O (Lecture 6)
- `with open(path) as file:`. Modes `"r"`, `"w"` (erases!), `"a"` (appends), binary `"rb"`/`"wb"`.
- `for line in file`, `line.rstrip()`, `file.write("...\n")`, `print(x, file=file)`.
- CSV: `csv.reader`, `csv.DictReader`, `csv.writer`, `csv.DictWriter` (`writeheader()`, `writerow({...})`). Open output with `newline=""` on Windows. CSV values are strings. Never split CSV by hand.
- Pillow: `pip install pillow`, `from PIL import Image`, `images[0].save("x.gif", save_all=True, append_images=images[1:], duration=200, loop=0)`.
- `tabulate`: `tabulate(rows, headers="firstrow", tablefmt="grid")`. Returns a string. Do not name my file `tabulate.py`.
- Command-line tools: check `len(sys.argv)`, check the extension, catch `FileNotFoundError`, `sys.exit("message")`.

## Problem set notes
- **Scourgify:** `DictReader`, split `name` on a comma, `DictWriter` with `first`, `last`, `house`. Output file mode `"w"` with `newline=""`, not `"a"` (append would double the header and rows on a second run).
- **Lines of Code:** skip blank and `#` lines using `line.lstrip()`. Needs the `.py` check. Docstring handling only if the page requires it.
- **Pizza Py:** read rows with `csv.reader`, then tabulate with the first row as the header. Needs the argument, `.csv` and file checks, or `list1[0]` crashes with `IndexError`.

## File organizer: what changed on the branch
- Usage message if `len(sys.argv) != 2`.
- Folder check with `is_dir()`.
- `.strip().strip('"').lstrip("\u202a")` on the pasted path.
- `moved` counter, printed once after the loop (the print had been indented inside the loop by mistake).
- Collision check: if `(dest / i.name).exists()`, skip it with a message.
- Renamed to `file_organizer.py`, README added.

## Git practice (done)
```
git checkout -b improve-organizer
git add .   /   git commit -m "message"
git push -u origin improve-organizer
(GitHub) Compare & pull request -> Create -> Files changed -> Merge -> Confirm
git checkout main
git pull
git branch -d improve-organizer
```
- If Git opens Vim: press Esc, type `:wq`, Enter. Set `git config --global core.editor "code --wait"`.

## Mistakes and fixes
| Mistake | Fix |
|---|---|
| #88 `nums1 = sorted(...)` outside the function and `nums1[:m+1]` | `nums1[:] = ...` and `nums1[:m]` |
| #88 patching the placeholder zeros with `pop()` | Never include placeholders: use `m`, and fill from the back |
| Unquoted path with a space gave "Usage" | Quote the path: `"E:/my folder"` |
| A pasted path had an invisible `\u202a` at the front, so `is_dir()` said False | Print `repr(sys.argv[1])` to see hidden characters. Strip with `.lstrip("\u202a")`. |
| `print(f"Moved {count} files")` indented inside the loop | De-indent to the level of `for` |
| Scourgify output opened with `"a"` | `"w"` plus `newline=""` |
| Pizza Py had no argument checks | Check count, `.csv`, and `FileNotFoundError` before reading |

## Lessons
- When a value "looks right" but fails, print `repr(value)`. It shows what is really in it.
- Debug by printing the facts first (`folder.exists()`, `folder.is_dir()`, the argument).
- Small commits on a branch are what a pull request shows reviewers.
- I did a full branch, PR, merge, pull cycle. It is stressful the first time and routine after a few repeats.
- Not yet fixed: skipped the handwritten recap again. Do a 10-minute version tomorrow morning, from memory.

## Still confusing
-

## Tomorrow (Sat 5 Dec): finish Week 1
1. Handwritten recap of Days 2 to 6 (10 to 15 min, from memory).
2. LeetCode 4 problems, with 2 cold redos (#704 Binary Search, #20 Valid Parentheses).
3. Figlet (20 min), then Problem Set 5 (tests for functions I already wrote).
4. Start the CLI expense tracker: add an expense, list expenses, save to a CSV with `csv.DictWriter`.
5. Week 1 review: tidy the repo (snake_case names, folders), pin the best repos, update READMEs.
6. Sunday: Lecture 8 (OOP), then Week 2 starts (HTTP, REST, JSON, FastAPI).
