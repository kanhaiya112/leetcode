class Solution:
    @staticmethod
    def int_to_str(num: int) -> str:
        int_char = {
            0: "0",
            1: "1",
            2: "2",
            3: "3",
            4: "4",
            5: "5",
            6: "6",
            7: "7",
            8: "8",
            9: "9",
        }
        result = []

        while 9 < num:
            result.append(int_char[num % 10])
            num //= 10
        result.append(int_char[num])
        # revese the result
        return "".join(result[::-1])

    @staticmethod
    def str_to_int(num: str) -> int:
        char_int = {
            "0": 0,
            "1": 1,
            "2": 2,
            "3": 3,
            "4": 4,
            "5": 5,
            "6": 6,
            "7": 7,
            "8": 8,
            "9": 9,
        }
        index = len(num) - 1
        multiplier = 1
        number = 0
        while -1 < index:
            number += char_int[num[index]] * multiplier
            index -= 1
            multiplier *= 10
        return number

    def multiply(self, num1: str, num2: str) -> str:
        res = self.str_to_int(num1) * self.str_to_int(num2)
        return self.int_to_str(res)


# Input: num1 = "2", num2 = "3"
# Output: "6"
