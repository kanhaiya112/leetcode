from typing import List


# https://leetcode.com/problems/search-in-rotated-sorted-array/description/
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        pivot = self.findPivot(nums)
        if pivot == 0:
            left, right = 0, nums.__len__() - 1
        elif target < nums[0]:
            left, right = pivot, nums.__len__() - 1
        elif target > nums[0]:
            left, right = 1, pivot - 1
        else:
            return 0
        while left <= right:
            mid = (left + right) // 2
            if target > nums[mid]:
                left = mid + 1
            elif target < nums[mid]:
                right = mid - 1
            else:
                return mid

        return -1

    @staticmethod
    def findPivot(nums: List[int]) -> int:
        i = 0

        if nums[0] > nums[-1]:
            target = nums[-1]
        else:
            return i
        left = 0
        right = nums.__len__() - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] > target:
                left = mid + 1
            elif nums[mid] <= target:
                target = nums[mid]
                right = mid - 1
                i = mid
        return i


nums = [5, 1, 3]
target = 3
if __name__ == "__main__":
    sol = Solution()
    # print(sol.findPivot(nums))
    print(sol.search(nums, target))
