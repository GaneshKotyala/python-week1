# Notes: Day 3, part 2 (Tue 1 Dec 2026)

## Progress today
- LeetCode: 6 of 6 done: #387, #169, #283, #344, #26, #268. Also tried #1201 (the daily question) with brute force: logic correct, too slow, needs binary search (Month 2 or 3).
- CS50P Lecture 4 (Libraries): done.
- Problem Set 4: Guessing Game done, Little Professor done, Emojize done (after fixing the file name). Figlet, Adieu Adieu, Bitcoin Index: not done yet (see "Skipped / to decide").
- Outdated (Problem Set 3) fixed with the one-`try` structure.

## Lecture 4: Libraries
- `import random` then `random.choice`, `random.randint`, `random.shuffle`. `from random import choice` lets you call `choice(...)` directly.
- `statistics.mean`, `sys.argv` (the command-line arguments, `sys.argv[0]` is the file name), `sys.exit()`.
- `pip install package` installs third-party packages. If `pip` is not found: `python -m pip install package`.
- APIs: `requests.get(url).json()` returns a dictionary. A server sends JSON, my code reads it. Week 2 is the other side (I build the API with FastAPI).
- Writing my own module and importing it from another file.

## LeetCode patterns
| Problem | Idea |
|---|---|
| #387 First Unique Character | Count letters in a dict, then loop over the **original string** by position and return the first index with count 1. (`Counter` and `enumerate` make it shorter.) |
| #169 Majority Element | Dict counting, or `sorted(nums)[len(nums)//2]` because the majority fills more than half. |
| #283 Move Zeroes | Two pointers: `write` position, copy non-zeros to the front (`nums[write] = nums[i]`), fill the rest with 0. In place. |
| #344 Reverse String | Swap `s[i]` and `s[-i-1]` for the first half. `s[::-1]` alone does not change the original list, use `s[:] = s[::-1]` or `s.reverse()`. |
| #26 Remove Duplicates (sorted) | `write = 1`, copy `nums[i]` when it differs from `nums[i-1]`, return `write`. |
| #268 Missing Number | Set check, or `n*(n+1)//2 - sum(nums)`. Known total minus actual sum. |

## Mistakes and fixes today
| Mistake | Fix |
|---|---|
| #387: returned `list(count).index(n)`, the position among **distinct** letters | Return the position in the original string. |
| #283: wrote `nums[write] == nums[i]` (comparison, copies nothing) | `=` to assign. |
| #283: 4 attempts, each patching the last | Stop, write a plan, trace a small example, then code. |
| Little Professor: `int(input())` crashed on text | Catch `ValueError` and count it as a wrong try (`EEE`). |
| Little Professor: level 1 used 1-9 | Level 1 is 0-9. |
| Little Professor: one big loop with a `fault` counter, duplicated branches | Questions in an outer loop, tries in an inner loop. |
| Emojize: file named `emoji.py` shadowed the `emoji` package, so `emojize` was missing | Never name my file after a module I import. Use `emojize.py`. |
| #1201: brute force counted one number at a time | Needs binary search plus inclusion-exclusion. Later. |

## Rules I am keeping
- Plan in words, trace by hand, then code. If I am on attempt 3, stop patching.
- Brute force first, then ask "what am I repeating that I could remember?".
- Don't name my files `random.py`, `emoji.py`, `inflect.py`, `requests.py`, `test.py`.
- `=` stores, `==` compares. Check which one I typed when nothing changes.
- In-place problems: assign by position (`nums[i] = ...`), never `nums = [...]`.
- Writing from memory the next day is what makes it stick.

## Reflection
- Worry: "how do I code like this, will I get there?" Answer: it comes from volume. Easy problems feel natural around 50 to 80 solved, mediums around 100 to 150. Keep collecting patterns, not problems.
- Two days ago I could not write a `for` loop. Today the structure was right on Move Zeroes and the bug was one `=`.

## Skipped / to decide
- Figlet (uses `sys.argv`, useful before the file organizer): do tomorrow morning, 20 minutes.
- Adieu, Adieu: low value, optional.
- Bitcoin Index: the API may need a key. If so, replace it with any free public JSON API using `requests`.

## Checks
- LeetCode solved count: 41 shown on my profile. The Day 2 notes said "about 8", so correct that line.
- Handwritten recap for Days 2 and 3: still to write (5 things: dict counting, three patterns, `while True` + `try` + `continue`, indentation, Windows EOF).

## Tomorrow (Day 4, Wed 2 Dec)
1. Handwritten recap (15 min).
2. 5 LeetCode: #20, #14, #9, #167, #704.
3. Figlet (20 min).
4. Lecture 5 (unit tests, pytest) and Problem Set 5.
5. File organizer script (first small project), using `sys.argv`.
6. Evening: Git branches and a pull request on a small repo.