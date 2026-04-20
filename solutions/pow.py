# https://leetcode.com/problems/powx-n/description/


class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1
        elif x == 0:
            return 0

        inversed = False
        if n < 0:  # power negative to positive
            inversed = True
            n *= -1
        if n == 1:
            return (1 / x) if inversed else x

        power = 2
        result = x * x
        while power != n:
            if (power + power) < n:
                power += power
                result *= result
            elif (n - power) // 2:
                power += 2
                result *= x * x
            else:
                power += 1
                result *= x

        return (1 / result) if inversed else result


x = 0.00001
n = 2147483647
if __name__ == "__main__":
    sol = Solution()
    print(sol.myPow(x, n))
