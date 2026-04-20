class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        first = True
        prefix = ""
        index = 0

        while index < len(min(strs)):
            for word in strs:
                letter = word[index]
                if first:
                    prefix += letter
                    first = False

                else:
                    if prefix[-1] != letter:
                        return prefix[:-1]

            index += 1
            first = True

        return prefix


if __name__ == "__main__":
    data = ["flower", "flow", "flight"]
    print(Solution().longestCommonPrefix(data))
