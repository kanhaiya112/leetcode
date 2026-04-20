class Solution:
    def countOperations(self, num1: int, num2: int) -> int:
        if num1 == 0 or num2 == 0:
            return 0
        operation = 1
        while num1 != num2:
            if num1 < num2:
                num2 -= num1
            else:
                num1 -= num2
            operation += 1

        return operation


if __name__ == "__main__":
    solution = Solution()
    print(solution.countOperations(2, 3))
