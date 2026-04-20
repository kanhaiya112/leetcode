from typing import List


class Solution:
    def maximumUniqueSubarray(self, nums: List[int]) -> int:
        length = len(nums)
        if length == 0:
            return 0
        start = 0
        end = 1
        seen_nums = {nums[start]: start}
        subarray_sum = nums[start]
        total_sum = subarray_sum

        while end < length:
            num = nums[end]
            seen_num = seen_nums.get(num)
            if seen_num is not None:
                if total_sum > subarray_sum:
                    subarray_sum = total_sum

                for n in nums[start:seen_num]:
                    seen_nums.pop(n)
                    total_sum -= n
                start = seen_num + 1
            else:
                total_sum += num
            seen_nums[num] = end
            end += 1

        if total_sum > subarray_sum:
            return total_sum
        return subarray_sum


nums = [4, 2, 4, 5, 6, 6]
if __name__ == "__main__":
    print(16911)
    sol = Solution()
    print(sol.maximumUniqueSubarray(nums))
