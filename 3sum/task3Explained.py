# 3Sum

## Task

Given an integer array `nums`, return all unique triplets `[nums[i], nums[j], nums[k]]` such that:
- `i`, `j`, and `k` are distinct indices (`i != j`, `i != k`, and `j != k`).
- `nums[i] + nums[j] + nums[k] == 0`.

The solution set must not contain duplicate triplets, and the order of triplets or elements inside a triplet does not matter.

- **Example 1:** `nums = [-1, 0, 1, 2, -1, -4]` -> `[[-1, -1, 2], [-1, 0, 1]]`
- **Example 2:** `nums = [0, 1, 1]` -> `[]`
- **Example 3:** `nums = [0, 0, 0]` -> `[[0, 0, 0]]`

---

## Approach: Sort + Two Pointers

1. **Sort `nums`** in ascending order so elements are ordered and duplicate values sit next to each other.
2. **Fix the first element (`nums[i]`)** in a loop from index `0` to `len(nums) - 3`:
   - If `nums[i] > 0`, break early—since the array is sorted, no three numbers from here on can sum to `0`.
   - If `i > 0` and `nums[i] == nums[i - 1]`, skip `i` to avoid duplicate triplets starting with the same number.
3. **Use two pointers (`left = i + 1`, `right = len(nums) - 1`)** to find pairs that sum to `-nums[i]`:
   - Compute `total = nums[i] + nums[left] + nums[right]`.
   - If `total < 0`, move `left += 1` to increase the sum.
   - If `total > 0`, move `right -= 1` to decrease the sum.
   - If `total == 0`, record `[nums[i], nums[left], nums[right]]`, then move both pointers inward and skip any duplicate values on `left` and `right`.

### Complexity

- **Time Complexity:** O(n^2), where n is the length of `nums` (sorting takes O(n log n), and the outer loop plus two-pointer scan takes O(n^2)).
- **Space Complexity:** O(1) extra space excluding the output list (or O(n) depending on the sorting implementation).

---

## Solution (Python)

```python
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res = []

        for i in range(len(nums) - 2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left, right = i + 1, len(nums) - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    res.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return res
