# Notes: Day 1 (29 Nov 2026)

## CS50P Lecture 0: Functions, Variables
- `print()` shows output. `input()` reads text and always returns a **string**.
- Variables: `name = input("Name: ")`
- Convert types: `int("5")`, `float("2.5")`
- f-strings: `print(f"Hello, {name}")`
- String methods: `.strip()` removes extra spaces, `.title()` capitalizes each word, `.lower()`, `.replace(old, new)`
- `round(x, n)` rounds to n decimal places
- Define a function: `def name(params):` with an indented body, ending the line with `:`

## CS50P Lecture 1: Conditionals
- Comparison: `>  <  >=  <=  ==  !=` (`==` compares, `=` assigns)
- `if` / `elif` / `else`, each ending with `:`
- Combine with `and`, `or`
- `%` (modulo) gives the remainder. `n % 2 == 0` means n is even.
- Functions can `return` a value instead of printing it
- `match` is a cleaner way to handle many cases

## Common mistakes I made or saw
- `=` instead of `==` in a condition
- Wrong indentation. Python uses it to mark code blocks. 4 spaces per level.
- `true`/`false` are wrong in Python. It's `True`/`False`.
- Typo in a variable name (`num` vs `nums`) gives a NameError

## Git and GitHub
- Basic flow: `git add .` then `git commit -m "message"` then `git push`
- 403 on push = Git sent saved login of the wrong account. Fix: remove `git:https://github.com` entries in Windows Credential Manager.
- Commit email must be verified on my GitHub account, or commits won't show on my contribution graph.
- Check identity with `git config user.name` and `git config user.email`

## LeetCode basics
- Write code inside the function and `return` the answer. Don't `print`.
- `class Solution` and `self` are boilerplate for now. Don't rename the function.
- Python on Windows: use `python`, not `python3`.
- Run the examples first, then Submit.

## DSA: the pattern
**A set or dict remembers what I've already seen, which turns an O(n^2) nested loop into O(n).**

### 217 Contains Duplicate
- Brute force: nested loop comparing every pair. Correct, but Time Limit Exceeded on big inputs (65/80).
- Better: keep a `seen` set. For each number, if it's in `seen` return True, else add it.
- One-liner: `len(nums) != len(set(nums))` because a set drops duplicates.

### 242 Valid Anagram
- My first attempt checked only "is each letter of s in t". Wrong, because it ignores counts. Example: `aab` vs `abb`.
- Correct: compare sorted strings, `sorted(s) == sorted(t)`.
- Other way: count letters of each string in a dict, then compare the dicts. (Do after Lecture 2.)

### 1 Two Sum
- Brute force: nested loop, check `nums[i] + nums[j] == target`, return `[i, j]` (positions, not values).
- Fast version: dict of numbers seen so far. For each number, check whether `target - num` is already in the dict. (Do after Lecture 2.)

## Still confusing
-

## Tomorrow
1. CS50P Lecture 2 (loops, lists, dictionaries).
2. Redo Valid Anagram with a dict count and Two Sum with a dict.
3. Problem Set 1.
4. 3 new easy LeetCode problems.
5. Commit and push notes.