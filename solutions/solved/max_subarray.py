# https://leetcode.com/problems/maximum-subarray/description/
from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = nums[0]
        current_sum = max_sum
        for n in nums[1:]:
            if current_sum < 0:
                current_sum = n
            else:
                current_sum += n
            max_sum = max(max_sum, current_sum)
        return max_sum


nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
if __name__ == "__main__":
    sol = Solution()
    print(sol.maxSubArray(nums))
