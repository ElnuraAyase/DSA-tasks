### Optimal Approach: One-Pass Hash Map

To find two indices `i` and `j` where `nums[i] + nums[j] == target` in **O(n)** time, we can store each number we have seen along with its index in a hash map (`value -> index`).

As we iterate through `nums` at index `i`:

1. Compute the needed complement: `complement = target - nums[i]`.
2. Check if `complement` is already in the hash map.
* If it is, we found the pair: `[seen[complement], i]`. Since `seen[complement]` was recorded at an earlier index, it is guaranteed to be smaller than `i`.


3. Otherwise, store `seen[nums[i]] = i` and continue.

This handles duplicate values like Example 3 (`nums = [5, 5], target = 10`) naturally: at `i = 0`, `5` is stored (`{5: 0}`); at `i = 1`, `10 - 5 = 5` is found at index `0`, returning `[0, 1]`.

### Code Example (Python)

```python
from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        return []

```

### Complexity Analysis

* **Time Complexity:** `O(n)` — We traverse `nums` once, and each hash map lookup/insertion takes `O(1)` average time.
* **Space Complexity:** `O(n)` — In the worst case, the hash map stores up to `n - 1` elements before finding the pair.
