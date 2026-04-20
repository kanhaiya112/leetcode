from typing import List


class Solution:
    # https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
    @staticmethod
    def binarySearch(nums: list[int], target: int, left_pos: bool) -> int:
        i = -1
        left = 0
        right = nums.__len__() - 1
        while left <= right:
            middle = (left + right) // 2
            if nums[middle] < target:
                left = middle + 1
            elif nums[middle] > target:
                right = middle - 1
            else:
                i = middle
                if left_pos:
                    right = middle - 1
                else:
                    left = middle + 1
        return i

    def searchRange(self, nums: List[int], target: int) -> List[int]:
        return [
            self.binarySearch(nums, target, True),
            self.binarySearch(nums, target, False),
        ]


nums = [5, 7, 7, 8, 8, 10]
# target = 8
# Output: [3,4]
if __name__ == "__main__":
    sol = Solution()
    print(sol.binarySearch(nums, 0, True))
