# https://leetcode.com/problems/sqrtx/
# https://leetcode.com/problems/valid-perfect-square/description/
class Solution:
    def mySqrt(self, x: int) -> int:
        if x == 1:
            return 1
        left = 0
        right = x // 2
        result = 0
        while left <= right:
            middle = (left + right) // 2
            square = (middle) ** 2
            if square < x:
                result = middle
                left = middle + 1
            elif square > x:
                right = middle - 1
            else:
                return middle

        return result

    def isPerfectSquare(self, num: int) -> bool:
        if num == 1 or num == 0:
            return True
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
                return True
        return False


if __name__ == "__main__":
    sol = Solution()
    print(sol.mySqrt(4))
