# https://leetcode.com/problems/majority-element-ii/description/
from typing import List


class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        # nums.sort()
        # num = nums[0]
        # output = []
        hash_table: dict[int, int] = {}
        for i in nums:
            seen_times = hash_table.get(i, -1)
            if seen_times != -1:
                hash_table[i] = seen_times + 1
            else:
                hash_table[i] = 1
        max_limit = len(nums) // 3

        return [key for key, value in hash_table.items() if value > max_limit]


nums = [3, 2, 3]
if __name__ == "__main__":
    sol = Solution()
    print(sol.majorityElement(nums))
