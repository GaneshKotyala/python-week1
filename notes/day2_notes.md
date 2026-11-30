# Notes: Day 2 (30 Nov 2026)

## Progress today
- CS50P Lecture 2 (Loops): done
- Problem Set 1 (all 5): done
- Problem Set 2: camelCase, Coke, twttr (done in about 24 min), Vanity Plates (done after several rounds of debugging). Nutrition Facts skipped on purpose (it is a lookup table; the dict practice came from LeetCode instead).
- LeetCode: #242 (dict version), #1 (dict version), #121, #125, #49. All accepted.
- Repo reorganized into folders: `Day1_L0_L1_Pset0`, `day2/L2`, `day2/Pset1`, `day2/Pset2`, `notes`.

## CS50P Lecture 2: Loops
- `while` repeats while a condition is True. `for` repeats over a sequence.
- `for i in range(n)` gives 0 to n-1. `range(a, b)` gives a to b-1.
- Lists: `fruits = ["a", "b"]`, `len(fruits)`, `fruits[0]`, `.append(x)`
- Looping over a list: `for item in fruits:`
- Looping with positions: `for i in range(len(fruits)):` then `fruits[i]`
- `continue` skips to the next loop round. `break` leaves the loop.
- Dictionaries: key to value. `d = {}`, `d[key] = value`, `key in d` checks keys.
- `d.values()`, `d.keys()`, `d.items()` give views of a dict. Wrap in `list(...)` for a real list.

## Useful string methods from the problem sets
- `.isalpha()`, `.isdigit()`, `.isalnum()`, `.isupper()`, `.lower()`
- `"".join(list_of_chars)` joins characters into a string
- `sorted(text)` gives a sorted list of characters
- `text[::-1]` reverses a string

## DSA patterns
1. **Remember what you have seen** (set or dict) so one loop does the work of two.
2. **Sort the letters to make a key** for anagram problems.
3. **One pass with a running value** (lowest price so far, best profit so far).

### #242 Valid Anagram
- Count letters of each string in a dict, then compare the two dicts.
- Sorted version: `sorted(s) == sorted(t)`.

### #1 Two Sum (dict version)
- `seen` maps number to its position. For each number, look for `target - num` in `seen`.
- Check the dict **before** adding the current number, so a number does not pair with itself.
- Return `[seen[partner], i]`.

### #121 Best Time to Buy and Sell Stock
- Brute force (nested loop) works but gets Time Limit Exceeded.
- One pass: keep `lowest` price so far and `best` profit. Profit if sold today = `price - lowest`.

### #125 Valid Palindrome
- Build a cleaned string with only letters and numbers, lowercase. Compare to its reverse.
- Shortest form: `t == t[::-1]`. Two-pointer form needs only half the comparisons.

### #49 Group Anagrams
- Key = `"".join(sorted(word))`. Value = list of words with that key.
- Return `list(obj.values())`.

## My mistakes today (and the fix)
| Mistake | Fix |
|---|---|
| Nested-loop Contains Duplicate: Time Limit Exceeded | Use a `set` (or `len(nums) != len(set(nums))`) |
| Valid Anagram: checked only "is each letter in t" | Compare letter counts (dict) or sorted strings |
| `count_s["i"]` with quotes used the text "i", not the loop variable | Remove the quotes: `count_s[i]` |
| `seen[nums[i]] = i` outside the for loop in Two Sum | Indent it inside the loop. Indentation decides what repeats. |
| `return false` indentation error, `true`/`false` lowercase, `num` vs `nums` | 4 spaces per level, `True`/`False`, check variable names |
| Vanity Plates: `s[0] != 0` compared a string to an int, and `s[0]` was never the right character | Check the **first number's** character, once, with `"0"` in quotes, then `break` |
| Vanity Plates: `or s[j] == "0"` rejected every 0 after the first number (so `CS50` failed) | Only the first number cannot be 0 |
| Dict value was a string, not a list, and used `.add` | Value must be `[word]`, and lists use `.append` |
| Named a variable `max`, which hides the built-in | Use `best` or `max_profit` |
| Function returned nothing for one case (gives `None`, which counts as False) | Add an explicit `return False` |

## Debugging habits that worked
- Trace the code by hand with a small example (for example `CS50`, `CS05`, `aab` vs `abb`).
- Print the dict or variable before the return.
- Write the rules down as separate small checks with early `return False`, and `return True` once at the end.
- Test edge cases: empty, shortest, longest, all same, punctuation.

## Remarks
- Brute force first, then improve. Both versions go in notes.
- Found solutions are fine to learn from, but I must be able to explain every line, then rewrite it from memory a day later.
- Skipping problems that only repeat a skill I already have is fine. Dictionaries are still needed for Week 2 (JSON, FastAPI).
- Hardest part today: Vanity Plates. Four rules, and the interaction between "numbers at the end" and "first number not 0".

## Still confusing
-

## Checkpoints
- LeetCode solved so far: about 8 (217, 242, 1, 121, 125, 49, plus earlier practice). Target 150 by Month 4.
- Commits pushed: yes. Notes pushed: day 1, day 2.

## Tomorrow (Day 3)
1. CS50P Lecture 3 (Exceptions) and Problem Set 3.
2. Redo from memory: #125 with the `// 2` loop, #121 one-pass, #49.
3. 3 new easy problems (two pointers and hash map).
4. Start the file organizer script (Week 1 tool 2).
5. Revise this page before starting.