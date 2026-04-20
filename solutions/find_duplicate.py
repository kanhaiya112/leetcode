from typing import List


class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        duplicate = []
        index = 0
        length = len(nums)
        while index < length:
            num = nums[index]
            temp = (num if num > 0 else -1 * num) - 1
            if nums[temp] > 0:
                nums[temp] = -1 * nums[temp]
            else:
                duplicate.append(temp + 1)
            index += 1
        return duplicate


nums = [4, 3, 2, 7, 8, 2, 3, 1]

if __name__ == "__main__":
    sol = Solution()
    print(sol.findDuplicates(nums))
