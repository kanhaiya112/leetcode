class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(t) != len(s):
            return False
        char_dict: dict[str, int] = {}
        for char in s:
            if c := char_dict.get(char):
                char_dict[char] = c + 1
            else:
                char_dict[char] = 1

        for c in t:
            if char_dict.get(c):
                char_dict[c] -= 1
            else:
                return False
        return True


s = "rat"
t = "car"

if __name__ == "__main__":
    solution = Solution()
    print(solution.isAnagram(s, t))
