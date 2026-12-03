### Problem: 3Sum Closest

Given an integer array `nums` of length `n` and an integer `target`, find **three integers** in `nums` such that the sum is **closest** to `target`.

Return the **sum** of the three integers. You may assume that each input would have **exactly one** solution.

#### Example 1

* **Input:** `nums = [-1, 2, 1, -4]`, `target = 1`
* **Output:** `2`
* **Explanation:** The sum that is closest to `1` is `2` (`-1 + 2 + 1 = 2`).

#### Example 2

* **Input:** `nums = [0, 0, 0]`, `target = 1`
* **Output:** `0`
* **Explanation:** The sum closest to `1` is `0` (`0 + 0 + 0 = 0`).

---

### Hints

* **Hint 1 (Same Foundation as 3Sum):** Start the exact same way as standard 3Sum—sort `nums`, pick one element with index `i`, and use `left` and `right` pointers to scan the rest of the array.
* **Hint 2 (No Exact Zero Match Needed):** Instead of checking if `current_sum == 0`, compare `abs(current_sum - target)` against `abs(closest_sum - target)` to see which sum is closer to `target`.
* **Hint 3 (How to Move Pointers):** Even when you update `closest_sum`, you still need to move `left` or `right`:
* If `current_sum < target`, move `left` right (`left += 1`) to get closer to `target` from below.
* If `current_sum > target`, move `right` left (`right -= 1`) to get closer to `target` from above.
* If `current_sum == target`, you cannot get any closer than distance `0`, so you can immediately return `current_sum`!
