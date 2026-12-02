# Notes: Day 4 (Wed 2 Dec 2026)

## Progress today
- LeetCode: 6 done: #11, #20, #9, #167, #14, #704.
- CS50P Lecture 5 (Unit Tests): watched, did not type along. Remember: import the function, add `__init__.py` only when importing across folders, write `test_...` functions with `assert`, run `pytest`.
- File organizer (first small project): started. Lists the files, moves images into an `images` folder. Works.
- Not done, moved to tomorrow: Figlet, Problem Set 5.

## DSA patterns
| Problem | Idea |
|---|---|
| #11 Container With Most Water | Two pointers at the ends. Area = shorter line x distance. Move the pointer at the **shorter** line inward, because that line limits every container that keeps it. O(n). |
| #20 Valid Parentheses | Stack. Push openers, pop to match closers. Check the stack is **non-empty** before reading `stack[-1]`. Valid only if the stack is empty at the end. A dict maps closer to opener. |
| #9 Palindrome Number | String: `s == s[::-1]`. Digit loop: `digit = x % 10`, `x = x // 10`, `rev = rev * 10 + digit`. |
| #167 Two Sum II (sorted) | Two pointers. Sum too small, move `left` up. Too big, move `right` down. Return 1-indexed positions. |
| #14 Longest Common Prefix | Outer loop over **positions** of the first word, inner loop over the other words. On the first mismatch (or a word too short) return `first[:i]`. Otherwise return `first`. |
| #704 Binary Search | `left = 0`, `right = len - 1`, `while left <= right`, `mid = (left + right) // 2`. Found: return. Too small: `left = mid + 1`. Too big: `right = mid - 1`. End: return -1. |

## Cues for spotting two pointers
- Input is sorted, or sorting helps.
- Pairs, or "left side and right side".
- The brute force is two nested loops over positions.
- "In place", or the ends move inward.
- Ask: "my brute force looks at every pair, can I rule out many pairs at once?"

## My problem-solving method (use every time)
1. Do the example **by hand** on paper first.
2. Write what I did as plain-word steps.
3. Words like "for each" mean loops. The order I described them is the loop order.
4. Decide when it stops and what it returns.
5. List edge cases.
6. Code line by line from the steps.
7. Test the hand example, then edge cases. Print values per round if wrong.
If I am on attempt 3, stop patching and go back to steps 1 and 2.

## File organizer notes (pathlib)
- `folder = Path(sys.argv[1])`, `folder.iterdir()`, `item.is_file()`, `item.suffix.lower()`, `item.name`
- `dest = folder / "images"`, `dest.mkdir(exist_ok=True)`, `item.rename(dest / item.name)`
- `types.get(suffix, "other")` gives a default for unknown extensions.
- Test on a **copy** of a messy folder.
- Windows paths in code: `\` starts an escape code in a normal string (`\f` became a form-feed and ate the `f`). Use forward slashes `E:/a/b`, a raw string `r"E:\a\b"`, or double backslashes. Paths from `sys.argv` or `input()` are fine.
- Next improvements: 1) dict mapping for all types plus `other`, 2) `is_file()` check, 3) print what moved and a total, 4) missing argument or bad folder: message and `sys.exit(1)`, 5) README with before/after.

## Mistakes and fixes
| Mistake | Fix |
|---|---|
| #20 `stack[-1]` on an empty stack: IndexError on `"]"` | `elif stack and obj[i] == stack[-1]` |
| #9 `r_num = r_num*10 + 1` | Add the digit `i`, not 1 |
| #9 commented code by putting it inside the docstring | Use `#` or keep it in notes |
| #14 `range(1, len(strs)-1)` skipped the last word, `for j in strs[0]` looped over characters | `range(...)` over positions, loop the other words |
| `emoji.py` file name shadowed the package (Day 3) | Never name a file after an imported module |
| Windows path with `\f` in a normal string | Forward slashes or raw string |

## Working preferences
- Keep hints small unless I ask for more.
- Typing along is not needed for simple lectures if I can do a quick check afterwards.

## Still confusing
-

## Tomorrow (Day 5, Thu 3 Dec)
1. Morning: Figlet (20 min), then Problem Set 5 (tests for functions I already wrote).
2. Redo from a blank editor: #704 and #20. Five new problems: #35, #136, #88, #53, plus #121 redo.
3. Finish the file organizer (items 1 to 5 above), commit, README with before/after.
4. Git practice: create a branch, commit, open a pull request, merge it.
5. Lecture 6 (File I/O) if time, then start the CLI expense tracker.
