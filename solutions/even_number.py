# https://leetcode.com/problems/most-frequent-even-element/description/
from typing import List


class Solution:
    def mostFrequentEven(self, nums: List[int]) -> int:
        evens: dict[int, int] = {}
        output = -1
        for i in nums:
            if i % 2 == 0:
                even = evens.get(i, -1)
                if even != -1:
                    evens[i] = even + 1
                else:
                    evens[i] = 1
        return output


# Input: nums = [0,1,2,2,4,4,1]
# Output: 2
