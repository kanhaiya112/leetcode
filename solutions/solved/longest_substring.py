class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # https://leetcode.com/problems/longest-substring-without-repeating-characters/
        length = len(s)
        if length == 0:
            return 0

        start = 0
        end = 1
        longest_substring = 1
        seen_chars = {s[start]: start}
        while end < length:
            char = s[end]
            num = seen_chars.get(char)
            if num is not None:
                # duplicate character found
                if num >= start:
                    # duplicate character in current substring position
                    if (end - start) > longest_substring:
                        longest_substring = end - start
                    start = num + 1
                else:
                    # outside of substring position
                    # simply remove the character
                    seen_chars.pop(char)
            seen_chars[char] = end
            end += 1
            
        if (end - start) > longest_substring:
            longest_substring = end - start
        return longest_substring


tests = [
    ("abcabcbb", 3),
    ("bbbbb", 1),
    ("pwwkew", 3),
    ("au", 2),
    (" ", 1),
]
if __name__ == "__main__":
    sol = Solution()
    sol.lengthOfLongestSubstring("pwwkew")
    for s, expected in tests:
        result = sol.lengthOfLongestSubstring(s)
        if result != expected:
            print("<----Failed------>", f"{s = }, {expected = }, {result = }")
        else:
            print("Passed =>", s)
