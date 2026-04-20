from typing import List


class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        index = 0
        end = len(nums)
        while index < end:
            if nums[index] == val:
                end -= 1
                nums[index], nums[end] = nums[end], 0
            else:
                index += 1
        return end

    def removeDuplicates(self, nums: List[int]) -> int:
        length = len(nums)
        if length == 0:
            return 0

        start = 1
        prev = 0
        while start < length:
            if nums[start] != nums[prev]:
                prev += 1
                nums[prev] = nums[start]
            start += 1
        return prev + 1


nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
expected = [0, 1, 2, 3, 4]
if __name__ == "__main__":
    sol = Solution()
    print(sol.removeDuplicates(nums))
    print(expected)
