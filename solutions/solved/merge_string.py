class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        word1_len = len(word1)
        word2_len = len(word2)

        if word1_len < word2_len:
            min_length = word1_len
            subword= word2[min_length:]
        else:
            min_length = word2_len
            subword= word1[min_length:]

        char_list = []
        index = 0
        while index < min_length:
            char_list.append(word1[index])
            char_list.append(word2[index])
            index += 1
        
        for char in subword:
            char_list.append(char)
        
        return char_list


word1 = "abcd"
word2 = "pq"
if __name__ == "__main__":
    solution = Solution()
    print(solution.mergeAlternately(word1, word2))
