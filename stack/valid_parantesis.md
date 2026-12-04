```markdown
# Valid Parentheses

## Task

Given a string `s` containing only `'('`, `')'`, `'{'`, `'}'`, `'['`, and `']'`, determine whether `s` is valid.

A string is valid if:
1. Every opening bracket is closed by the same type of closing bracket.
2. Opening brackets are closed in the correct order.
3. Every closing bracket matches a prior opening bracket of the same type.

Return `true` if `s` is valid, or `false` otherwise.

- **Example 1:** `s = "[]"` -> `true`
- **Example 2:** `s = "([{}])"` -> `true`
- **Example 3:** `s = "[(])"` -> `false` (out of order)
- **Constraint:** `1 <= s.length <= 1000`

---

## What Is a Stack?

- **Non-technical (everyday life):** Think of a **stack of plates** on a cafeteria counter. You place new plates on top, and when you take a plate, you always grab the **top** one. You cannot pull a plate from the bottom without taking the ones above it off first. This rule is **LIFO: Last-In, First-Out**—the last thing put in is the first thing taken out.
- **Technical (computer science):** A stack is a linear data structure supporting two main operations on its top element:
  - **Push** (append): add an item to the top.
  - **Pop**: remove and return the top item.

Brackets behave the same way: when you open `'('`, then `'['`, the `'['` is the innermost (most recent) one, so it must close **before** `'('` closes.

---

## Solution (Python)

```python
class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {')': '(', '}': '{', ']': '['}
        stack = []

        for c in s:
            if c in pairs:
                if not stack or stack[-1] != pairs[c]:
                    return False
                stack.pop()
            else:
                stack.append(c)

        return len(stack) == 0

```

---

## Line-by-Line Code Explanation

### `pairs = {')': '(', '}': '{', ']': '['}`

* **Non-technical:** A cheat sheet linking each closing bracket back to the opening bracket it needs.
* **Technical:** A hash map (dictionary) mapping closing characters to their required opening character in O(1) lookup time.

### `stack = []`

* **Non-technical:** An empty tray where we set down open brackets waiting to be closed.
* **Technical:** A list used as a LIFO stack; `append()` pushes to the top (end) and `pop()` removes from the top (end).

### `for c in s:`

* **Non-technical:** Look at one character `c` in the string at a time, left to right.
* **Technical:** Iterates sequentially through each character `c` of string `s` in O(n) time.

### `if c in pairs:`

* **Non-technical:** Check if the character we are looking at right now is a **closing** bracket.
* **Technical:** Tests membership of `c` in `pairs` keys (`')'`, `'}'`, `']'`) in O(1) average time.

### `if not stack or stack[-1] != pairs[c]:`

* **Non-technical:** Two ways a closing bracket fails right away: either there is **no** open bracket waiting (`not stack`), or the most recent open bracket on top (`stack[-1]`) is the **wrong shape** for `c`.
* **Technical:** Evaluates short-circuit boolean conditions: `not stack` checks if the stack is empty (preventing an index error), and `stack[-1]` peeks at the top element without removing it to verify it equals `pairs[c]`.

### `return False`

* **Non-technical:** Stop immediately and report that the string is invalid.
* **Technical:** Early exit returning boolean `False` when a structural or type mismatch occurs.

### `stack.pop()`

* **Non-technical:** The top open bracket just got its matching closing bracket, so pick it off the top of the stack.
* **Technical:** Removes and discards the top element of `stack` in O(1) amortized time.

### `else:` / `stack.append(c)`

* **Non-technical:** If `c` is not a closing bracket, it must be an **opening** bracket—put it on top of the stack to be closed later.
* **Technical:** Pushes opening bracket `c` onto the top of `stack` in O(1) amortized time.

### `return len(stack) == 0`

* **Non-technical:** Once we reach the end of the string, every opening bracket should have been closed. If any are still sitting on the stack, it is invalid (`False`); if empty, it is valid (`True`).
* **Technical:** Checks whether `stack` is empty at loop termination, returning `True` if all brackets matched and `False` if unclosed opening brackets remain.

```

```
