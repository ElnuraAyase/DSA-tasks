from typing import List


class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        # Step 1: Sort the array
        nums.sort()

        # Step 2: Initialize closest_sum with the first three numbers
        closest_sum = nums[0] + nums[1] + nums[2]

        # Step 3: Fix the first element and use two pointers for the rest
        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1

            while left < right:
                current_sum = nums[i] + nums[left] + nums[right]

                # TODO 1: If current_sum equals target, return it immediately

                # TODO 2: Update closest_sum if current_sum is closer to target

                # TODO 3: Move left or right pointer based on current_sum vs target

        return closest_sum
