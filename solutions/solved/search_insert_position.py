from typing import List


class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        # https://leetcode.com/problems/search-insert-position/description/
        left = 0
        right = len(nums) - 1
        if nums[right] == target:
            return right
        elif nums[right] < target:
            return right + 1
        elif nums[left] >= target:
            return left
        elif right - left == 1:
            return left + 1
        while left != right:
            middle = (left + right) // 2
            num = nums[middle]
            if num == target:
                return middle
            elif num < target:
                if right - middle == 1:
                    return right
                left = middle
            elif num > target:
                if middle - left == 1:
                    return middle
                right = middle
        return left


nums = [1, 3, 5]
target = 4
if __name__ == "__main__":
    sol = Solution()
    print(sol.searchInsert(nums, target))
