# https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/description/
from typing import List


class Solution:
    def findMin(self, nums: List[int]) -> int:
        right = len(nums) - 1
        if nums[0] <= nums[-1]:
            return nums[0]
        elif right == 1:
            return nums[-1]

        minimum = nums[-1]
        left = 0
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] > minimum:
                left = mid + 1
            elif nums[mid] <= minimum:
                minimum = nums[mid]
                right = mid - 1

        return minimum


nums = [2,3,1]
if __name__ == "__main__":
    sol = Solution()
    print(sol.findMin(nums))
