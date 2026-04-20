# https://leetcode.com/problems/container-with-most-water/
from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        area = 0
        left = 0
        right = len(height) - 1
        while left < right:
            new_area = min(height[left], height[right]) * (right - left)
            if height[left] < height[right]:
                left = left + 1
            else:
                right = right - 1

            if new_area > area:
                area = new_area
        return area


height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
if __name__ == "__main__":
    sol = Solution()
    print(sol.maxArea(height))
