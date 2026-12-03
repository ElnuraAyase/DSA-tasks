### Optimal Approach: Sorting + Two Pointers

We can reduce the 3Sum problem (`a + b + c = 0`) to a sorted **Two Sum** problem (`b + c = -a`) by sorting the array first in **O(n log n)** time. Sorting makes it straightforward to adjust pointers based on the current sum and skip duplicate values without extra hash sets.

1. **Sort `nums**` in ascending order.
2. **Iterate through `nums` with index `i**` (fixing the first element `nums[i]`):
* **Early exit:** If `nums[i] > 0`, no three numbers starting from `i` can sum to `0` because all remaining numbers are positive.
* **Skip duplicates for `i`:** If `i > 0` and `nums[i] == nums[i - 1]`, skip this iteration to avoid duplicate triplets.


3. **Use two pointers (`left = i + 1` and `right = len(nums) - 1`):**
* Calculate `total = nums[i] + nums[left] + nums[right]`.
* If `total < 0`, move `left` right (`left += 1`) to increase the sum.
* If `total > 0`, move `right` left (`right -= 1`) to decrease the sum.
* If `total == 0`, record `[nums[i], nums[left], nums[right]]`, then advance both pointers while skipping any adjacent duplicate values (`nums[left] == nums[left - 1]`).



### Code Example (Python)

```python
from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        for i in range(len(nums) - 2):
            # Since the array is sorted, no triplet can sum to 0 once nums[i] > 0
            if nums[i] > 0:
                break

            # Skip duplicate values for the first element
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
                    # Skip duplicate values for the second element
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

        return res

```

### Complexity Analysis

* **Time Complexity:** `O(n^2)` — Sorting takes `O(n log n)`, and the outer loop runs `O(n)` times with an inner two-pointer scan taking `O(n)` per iteration.
* **Space Complexity:** `O(1)` or `O(n)` auxiliary space depending on the sorting algorithm implementation (excluding the space required for the output list).
