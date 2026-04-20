# https://leetcode.com/problems/sum-of-square-numbers/
class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        i = 0
        while i != c:
            j = self.isPerfectSquare(c - i)
            if j is False:
                i += 1
            else:
                if j * j + i * i != c:
                    i += 1
                else:
                    return True
        return False

    @staticmethod
    def isPerfectSquare(num: int) -> int | bool:
        if num == 0:
            return 0
        if num == 1:
            return 1
        left = 0
        right = num // 2
        while left <= right:
            middle = (left + right) // 2
            square = (middle) ** 2
            if square < num:
                left = middle + 1
            elif square > num:
                right = middle - 1
            else:
                return middle
        return False


c = 999999999
if __name__ == "__main__":
    sol = Solution()
    print(sol.judgeSquareSum(c))
