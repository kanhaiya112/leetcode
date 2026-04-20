# https://leetcode.com/problems/maximum-product-subarray/
from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_product = nums[0]
        current_max = max_product
        for n in nums[1:]:
            if current_max != 0:
                current_max *= n
            else:
                current_max = n
            max_product = max(max_product, current_max)
        return max_product


nums = [3, -1, 4]
if __name__ == "__main__":
    sol = Solution()
    print(sol.maxProduct(nums))
