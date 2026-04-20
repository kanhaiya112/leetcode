# https://leetcode.com/problems/print-words-vertically/description/
from typing import List, Tuple


# Input: s = "HOW ARE YOU"
# Output: ["HAY","ORO","WEU"]
# Explanation: Each word is printed vertically.

class Solution:
    def printVertically(self, s: str) -> List[str]:
        # words, max_len = self.splitString(s)
        output = []
        return output

    @staticmethod
    def splitString(s: str, delimiter=" ") -> Tuple[List[str], int]:
        if s[-1] != " ":
            s = s + " "
        w = []
        max_len: int = 0
        word_len: int = 0
        splited_words = []
        for char in s:
            if char != delimiter:
                w.append(char)
                word_len += 1
            else:
                splited_words.append("".join(w))
                w.clear()
                if max_len < word_len:
                    max_len = word_len
                word_len = 0
        return (splited_words, max_len)


s = "Each word is printed vertically"
if __name__ == "__main__":
    sol = Solution()
    print(sol.splitString(s))
