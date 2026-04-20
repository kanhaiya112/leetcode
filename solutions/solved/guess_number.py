# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
def guess(num: int) -> int:
    pick = 1
    if num < pick:
        return 1
    elif num > pick:
        return -1
    return 0


# https://leetcode.com/problems/guess-number-higher-or-lower/description/


class Solution:
    def guessNumber(self, n: int) -> int:
        left = 0
        right = n
        while True:
            middle = (left + right) // 2
            target = guess(middle)
            if target  == -1:
                right = middle - 1
            elif target == 1:
                left = middle + 1
            else:
                return middle

if __name__ == '__main__':
    sol = Solution()
    print(sol.guessNumber(2))