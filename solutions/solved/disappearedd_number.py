from typing import List


class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        for el in nums:
            index = (el if el > 0 else -1 * el) - 1
            if nums[index] > 0:
                nums[index] = -1 * nums[index]

        return [(i + 1) for i in range(len(nums)) if nums[i] > 0]
