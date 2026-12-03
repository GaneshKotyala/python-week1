# Notes: Day 5 (Thu 3 Dec 2026)

## Progress today
- A slow day (friend's housewarming), so the plan was lighter. Still did 4 DSA problems and finished the core of the file organizer.
- LeetCode: #35 Search Insert Position, #136 Single Number, #20 Valid Parentheses (cold redo), #53 Maximum Subarray.
- File organizer: working. Dictionary maps extensions to folders, `.get(..., "other")` for unknown types, `is_file()` check, prints each move. Tested on a real folder of PDFs and images.
- Git: a `git pull` opened Vim for a merge commit message. Exited with Esc, then `:wq`. Set the editor to VS Code (`git config --global core.editor "code --wait"`).
- Not done (moved to tomorrow): Figlet, Problem Set 5, Lecture 6, handwritten recap of Days 2 to 5.

## DSA patterns
| Problem | Idea |
|---|---|
| #35 Search Insert Position | Binary search. When the loop ends without finding the target, `left` is the insert position. Correct moves: `nums[mid] > target` means `right = mid - 1`, else `left = mid + 1`. Loop is `while left <= right`. |
| #136 Single Number | Count with a dict, or a set that adds on the first sighting and removes on the second. XOR trick exists (`a ^ a = 0`). |
| #20 Valid Parentheses (redo) | Stack. Push openers, pop on a match. **Check the stack is non-empty before `stack[-1]`.** Second time making this mistake, fixed on the second try. |
| #53 Maximum Subarray | Kadane. `current = max(num, current + num)`, then `best = max(best, current)`. Two separate steps. O(n). |

## `dict.get`
- `d[key]` crashes with `KeyError` if the key is missing. `d.get(key, default)` returns the default instead.
- Counting shortcut: `d[key] = d.get(key, 0) + 1`.

## Mistakes and fixes
| Mistake | Fix |
|---|---|
| #35 `while left > right` and the two moves swapped | `left <= right`. Target is smaller: `right = mid - 1`. |
| #35 returned `right` at the end | Return `left`. |
| #53 slice `nums[i:j]` left out the last element | `nums[i:j+1]`, and use the same slice in the check and the assignment. |
| #53 started `best` at 0 | Start at `nums[0]` (all-negative lists). |
| #53 mixed "choose current" and "update best" in one if/elif | Two separate steps. `best` must never go down. |
| #20 `stack[-1]` on an empty stack (again) | `elif stack and ...` |
| Vim opened after `git pull` | Esc, `:wq`. Set `core.editor` to VS Code. |

## Lessons
- Mixing two decisions in one if/elif is a bug magnet. Do one decision per statement.
- Test with an input that **breaks** the idea, not just the example. `[10,-20,3]` found a bug that the example did not.
- LeetCode runtimes vary a lot between submissions. Compare complexity, not milliseconds. A call to `max()` costs slightly more than an inline `if`.
- Same bug twice (#20) means: write the rule in notes in my own words, and check it before running.

## Still confusing
-

## Tomorrow (Day 6, Fri 4 Dec)
1. Handwritten recap (Days 2 to 5, 15 minutes).
2. Redo from a blank editor: #53 and #35. New: #88 Merge Sorted Array, #121 redo, #350, #202.
3. Figlet (20 min), then Problem Set 5.
4. Organizer: bigger dictionary (use grouped `categories`), bad-input handling with `sys.exit(1)`, rename the file to `file_organizer.py`, README.
5. Git: do the above on a branch, push it, open a pull request on GitHub, merge it.
6. Lecture 6 (File I/O) and start the CLI expense tracker if time allows.