# 3Sum Explained Simply (Beginner's Guide)

## What is the Goal?

You are given a list of numbers (`nums`). Your job is to find **all unique groups of 3 numbers** that add up to `0`.

**Rules:**
* You cannot use the exact same item from the list twice in one group.
* You cannot have duplicate groups in your final answer (for example, `[-1, 0, 1]` and `[0, -1, 1]` count as the same group).

---

## The Big Idea (Why We Sort First)

If you tried every possible combination of 3 numbers, it would be very slow. Instead, we use two simple tricks:

1. **Sort the list from smallest to largest.**
   * Why? When numbers are in order, we know that moving **right** gives us *bigger* numbers, and moving **left** gives us *smaller* numbers.
   * Also, duplicate numbers sit right next to each other, making them easy to skip!

2. **Pick 1 number, then play "Higher or Lower" for the other 2.**
   * We lock in one number at a time (`nums[i]`).
   * Then, we place two markers (called **pointers**) on the rest of the list: one at the **left** (smallest remaining number) and one at the **right** (largest remaining number).
   * If the sum is **too small** (less than `0`), we move the `left` marker right to get a bigger number.
   * If the sum is **too big** (greater than `0`), we move the `right` marker left to get a smaller number.

---

## Step-by-Step Code Walkthrough

Here is the full code, broken down piece by piece:

### Step 1: Sort and Prepare
```python
nums.sort()
res = []
```
* **`nums.sort()`**: Puts the numbers in order from smallest to largest.
* **`res = []`**: Creates an empty list where we will save our winning groups of 3.

### Step 2: Pick the First Number (`i`)
```python
for i in range(len(nums) - 2):
    if nums[i] > 0:
        break

    if i > 0 and nums[i] == nums[i - 1]:
        continue
```
* **`for i in range(len(nums) - 2)`**: Picks the first number one by one. We stop 2 spots before the end because we still need room for 2 more numbers after `i`.
* **`if nums[i] > 0: break`**: Since the list is sorted, if our first number is already greater than `0`, every number after it is also greater than `0`. Positive numbers can never add up to `0`, so we can stop early!
* **`if i > 0 and nums[i] == nums[i - 1]: continue`**: If this number is the exact same as the one we just checked, skip it! Otherwise, we would end up finding the same groups twice.

### Step 3: Search with Left and Right Markers
```python
    left = i + 1
    right = len(nums) - 1

    while left < right:
        total = nums[i] + nums[left] + nums[right]

        if total < 0:
            left += 1
        elif total > 0:
            right -= 1
```
* **`left = i + 1`**: Places the left marker right after our first number.
* **`right = len(nums) - 1`**: Places the right marker at the very end of the list.
* **`while left < right`**: Keep searching until the two markers meet in the middle.
* **`if total < 0: left += 1`**: Our sum is too small! Move `left` forward to pick a larger number.
* **`elif total > 0: right -= 1`**: Our sum is too big! Move `right` backward to pick a smaller number.

### Step 4: Save the Match & Skip Duplicates
```python
        else:
            res.append([nums[i], nums[left], nums[right]])
            left += 1
            right -= 1
            while left < right and nums[left] == nums[left - 1]:
                left += 1
```
* **`else:`**: If `total` isn't less than `0` and isn't greater than `0`, it must equal `0`! We found a match!
* **`res.append(...)`**: Save the 3 numbers to our answer list.
* **`left += 1` and `right -= 1`**: Move both markers inward to see if there are any other pairs that work with `nums[i]`.
* **`while left < right and nums[left] == nums[left - 1]:`**: If the new `left` number is a duplicate of the one we just used, keep moving `left` forward so we don't save the same triplet again.

---

## Walkthrough Example

Imagine `nums = [-1, 0, 1, 2, -1, -4]`.

1. **Sort the list:**
   `[-4, -1, -1, 0, 1, 2]`

2. **Round 1: Pick `-4` (`i = 0`)**
   * `left` is `-1`, `right` is `2`.
   * `-4 + (-1) + 2 = -3` (Too small! Move `left` right).
   * Even as `left` moves all the way to `1`, `-4 + 1 + 2 = -1` (Still too small!).
   * Markers meet. No matches for `-4`.

3. **Round 2: Pick `-1` (`i = 1`)**
   * `left` is `-1` (at index 2), `right` is `2` (at index 5).
   * `-1 + (-1) + 2 = 0` -> **Match! Save `[-1, -1, 2]`.**
   * Move markers inward: `left` becomes `0`, `right` becomes `1`.
   * `-1 + 0 + 1 = 0` -> **Match! Save `[-1, 0, 1]`.**
   * Move markers inward: they cross each other, so Round 2 ends.

4. **Round 3: Next number is `-1` (`i = 2`)**
   * It's the same as the previous number (`-1`), so we **skip it**!

5. **Round 4: Pick `0` (`i = 3`)**
   * `left` is `1`, `right` is `2`.
   * `0 + 1 + 2 = 3` (Too big! Move `right` left).
   * Markers meet. Done!

**Final Answer:** `[[-1, -1, 2], [-1, 0, 1]]`

---

## How Fast Is It? (Simple Summary)

* **Speed (Time):** Much faster than checking every 3-number combination. Sorting + moving two markers inward takes roughly $n^2$ steps (if there are 100 numbers, around 10,000 quick checks instead of 1,000,000).
* **Memory (Space):** Very lightweight! It sorts the list directly and doesn't need extra lookup tables.
