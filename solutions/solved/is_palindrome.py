
class Solution:
    
    def longestPalindrome(self, s: str) -> str:
        index = 0
        length = len(s)
        j = length -1
        start , end = None, None
        while index < j:
            if s[index] == s[j]:
                index += 1
            else:
                j -=1 
            
                


# Input: s = "babad"
# Output: "bab"