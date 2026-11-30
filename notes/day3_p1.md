# Notes: Day 2 evening / Day 3 part 1 (30 Nov 2026, night)

## Progress
- CS50P Lecture 3 (Exceptions): done
- Problem Set 3: fuel gauge, Felipe's Taqueria, Grocery List done; Outdated first version written, needs the restructure below.

## Lecture 3: Exceptions
- `try` runs code that might fail. `except` handles the failure.
- Catch **specific** errors: `ValueError`, `ZeroDivisionError`, `KeyError`, `EOFError`. Do not use a bare `except`, it hides real bugs.
- `else` runs only if the `try` succeeded. `pass` does nothing. `raise` triggers an error on purpose.
- `while True` + `try` + `continue` in the `except` is the pattern for "ask again until valid".
- `EOFError` is raised by `input()` when the user ends input. Linux/Mac: Ctrl+D. **Windows: Ctrl+Z then Enter.** Code is the same either way: `except EOFError: break`.
- Catching `UnboundLocalError` or `TypeError` to patch a bug means the structure is wrong. Fix the structure.

## Key lesson: avoid stale variables
- If the `try` fails halfway and the code carries on, it uses old values of `x`, `y` from a previous round.
- Fix: put everything that can fail in **one** `try`, and `continue` in the `except` so nothing after it runs.

## Problem set notes
- **Fuel gauge:** `round(x / y * 100)`, print `f"{percent}%"`, 1% or less is `E`, 99% or more is `F`, `x > y` or `y == 0` means ask again. My first version printed `75 %` (comma adds a space) and floor-divided with `//`.
- **Taqueria:** dict of prices, `.title()` the input, `f"Total: ${total:.2f}"`. Remove debug prints. `print()` at the end so the prompt starts on a new line.
- **Grocery list:** dict of item to count, `.upper()`, `sorted(counts)` to print in order.
- **Outdated:** two date formats. Split on `/` or on `", "`, months dict, `f"{year}-{month:02}-{day:02}"`. Catch `(ValueError, KeyError)`. My first version crashed on `cat`, `9/8`, `Sept 8, 1636` and accepted `September 8 1636` without the comma.

## Mistakes
| Mistake | Fix |
|---|---|
| Patching errors one by one (`UnboundLocalError`, `TypeError`) | Restructure: one `try`, `continue` on failure |
| `print(x, "%")` adds a space | f-string: `f"{x}%"` |
| `//` rounds down | `round(...)` |
| Tried Ctrl+D on Windows | Ctrl+Z then Enter to test, same `EOFError` in code |
| Manual zero-padding with 4 branches | `:02` in an f-string |

## Still confusing
-

## Tomorrow
1. Apply the one-`try` restructure to Outdated and retest the bad inputs.
2. Handwritten recap of Lecture 3.
3. Lecture 4 (Libraries) and Problem Set 4.
4. 3 LeetCode problems: #387, #169, #283 (the optional ones skipped tonight).
5. Start the Week 1 file organizer script.