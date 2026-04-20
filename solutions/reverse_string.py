from typing import List


class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        required_loop = len(s) // 2
        i, j = 0, -1
        while i < required_loop:
            s[i], s[j] = s[j], s[i]
            i += 1
            j -= 1

    def reverseVowels(self, s: str) -> str:
        chars = [char for char in s]
        del s
        i, j = 0, len(chars) - 1
        vowels = {"a", "e", "i", "o", "u", "A", "E", "I", "O", "U"}
        while i < j and i != j:
            left_is = chars[i] in vowels
            right_is = chars[j] in vowels

            if left_is and right_is:
                chars[i], chars[j] = chars[j], chars[i]
                i += 1
                j -= 1
            elif left_is:
                j -= 1
            elif right_is:
                i += 1
            else:
                i += 1
                j -= 1
        return "".join(chars)


s = "a.b,."
s = "hello"
if __name__ == "__main__":
    sol = Solution()
    print(s)
    reversed = sol.reverseVowels(s)
    print(reversed)
