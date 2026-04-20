from io import StringIO


class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        start = -1
        len_haystack = len(haystack)
        len_needle = len(needle)
        if len_needle > len_haystack:
            return start
        i, j = 0, 0
        while j < len_needle:
            if haystack[i] == needle[j]:
                if start == -1:
                    start = i
                j += 1
                i += 1
            else:
                if start != -1:
                    j = 0
                    i = start + 1
                else:
                    i += 1

                start = -1
                if (i + len_needle) > len_haystack:
                    break

        return start

    def reverseWords(self, s: str) -> str:
        words = s.strip().split(" ")
        result = StringIO()
        index = words.__len__() - 1
        while -1 < index:
            word = words[index].strip()
            if word:
                result.write(word)
                result.write(" ")
            index -= 1
        return result.getvalue()[:-1]
