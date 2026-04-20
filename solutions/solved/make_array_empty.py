# https://leetcode.com/problems/minimum-number-of-operations-to-make-array-empty/description/
from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        operation = 0
        chars = {}
        for ch in nums:
            seen_char: int = chars.get(ch, -1)
            if seen_char != -1:
                chars[ch] = seen_char + 1
            else:
                chars[ch] = 1

        for value in chars.values():
            if value > 2:
                r = value % 3
                if r == 0:
                    # divisible by 3
                    operation += value // 3
                elif r == 2 or r == 1:
                    # divisible by 3 and 2
                    operation += value // 3
                    operation += 1
                else:
                    return -1
            elif value > 1:
                if value % 2 == 0:
                    # divisible by 2
                    operation += value // 2
                elif value % 2 == 1:
                    # divisible by 2 and 3
                    operation += value // 2
                else:
                    return -1
            else:
                return -1

        return operation


nums = [2, 3, 3, 2, 2, 4, 2, 3, 4]
if __name__ == "__main__":
    sol = Solution()
    print(sol.minOperations(nums))
