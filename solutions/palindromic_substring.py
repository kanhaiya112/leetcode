class Solution:
    def longestPalindrome(self, s: str) -> str:
        # https://leetcode.com/problems/longest-palindromic-substring/
        length = len(s)
        if length == 0:
            return ""

        start = 0
        substring = (0, 0)
        new_substring = None
        while start < length:
            temp_start = start
            end = length - 1
            temp_end = end
            while start < end:
                print((start, s[start]), (end, s[end]))
                if s[start] == s[end]:
                    if new_substring is None:
                        new_substring = (start, end + 1)
                        temp_end = end
                    start += 1
                    end -= 1
                elif new_substring:
                    end = temp_end - 1
                    new_substring = None
                    start = temp_start
                else:
                    end -= 1

            if new_substring:
                # if new_substring is greater than substring, then change substring
                if (substring[1] - substring[0]) < (
                    new_substring[1] - new_substring[0]
                ):
                    substring = new_substring
                    new_substring = None

            start = temp_start + 1

        return s[substring[0] : substring[1]] if (substring[0] + substring[1]) else s[0]


s = "abacab"
# s = "bacabab"
if __name__ == "__main__":
    sol = Solution()
    new = sol.longestPalindrome(s)
    print(new)
