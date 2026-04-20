from helpers.collections import Stack


class Solution:
    def isValid(self, string: str) -> bool:
        stack = Stack()
        i = 0
        for char in string:
            print(char, i)
            i += 1
            if char in (")", "]", "}") and stack.size():
                opening_bracket = stack.pop()
                if char == ")" and opening_bracket == "(":
                    continue

                elif char == "]" and opening_bracket == "[":
                    continue

                elif opening_bracket == "{":
                    continue
                else:
                    return False
            else:
                stack.push(char)

        return stack.size() == 0


if __name__ == "__main__":
    solution = Solution()
    print(solution.isValid("({{{{}}}))"))
