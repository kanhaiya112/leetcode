# Input: s = "2[abc]3[cd]ef"
# Output: "abcabccdcdcdef"
class Solution:
    def decodeString(self, s: str) -> str:
        is_repeater = True
        word, repeater, output = [], [], []
        for char in s:
            if char == "[":
                is_repeater = False
            elif char == "]":
                is_repeater = True
                num = "".join(repeater)
                if num.isdigit():
                    output.append(int(num) * "".join(word))
                else:
                    output.append(num)
                repeater.clear()
                word.clear()

            elif is_repeater:
                repeater.append(char)
            else:
                word.append(char)

        if data := "".join(repeater):
            output.append(data)

        return "".join(output)
