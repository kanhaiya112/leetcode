# https://leetcode.com/problems/group-anagrams/
from typing import Dict, List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_value: Dict[int, list[str]] = {}
        for w in strs:
            h_code = self.get_hash(w)
            words = hash_value.get(h_code, [])
            words.append(w)
            hash_value[h_code] = words

        return [words for words in hash_value.values()]

    @staticmethod
    def get_hash(word: str) -> int:
        h = 0
        for char in word:
            _c = ord(char)
            h += _c * (_c - 96)
        return h


words = ["eat", "tea", "tan", "ate", "nat", "bat"]
if __name__ == "__main__":
    sol = Solution()
    # print(sol.groupAnagrams(words))
    print([sol.get_hash(h) for h in ["duh", "ill"]])
