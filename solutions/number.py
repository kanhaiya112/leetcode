from typing import List

from helpers.number import Number

intToStr = Number().int_to_str


class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        str_nums = [intToStr(num) for num in nums]
        sorted_nums = sorted(str_nums, reverse=True)
        print(str_nums, sorted_nums, sep="\n")
        return "".join(sorted_nums)


# Input: nums = [3,30,34,5,9]
# Output: "9534330"
