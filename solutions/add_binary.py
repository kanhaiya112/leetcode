from typing import Tuple


class Solution:
    @staticmethod
    def _add(num_sum: int, carry: int) -> Tuple[int, str]:
        # return (carry:int, num:str)
        result = num_sum + carry
        if result == 2:
            return (1, "0")
        if result == 3:
            return (1, "1")
        return (0, "0")

    def addBinary(self, a: str, b: str) -> str:
        # I assume that the Length of a is greater then b
        if len(a) > len(b):
            a, b = b, a
        carry = 0
        output = []
        min_length = len(b)
        max_length = len(a)
        index = -1

        binary_dict = {"0": 0, "1": 1}
        while min_length < max_length:
            carry, num = self._add(binary_dict[a[index]] + binary_dict[b[index]], carry)
            output.append(num)
            index -= 1

        while -1 < min_length:
            carry, num = self._add(binary_dict[a[index]], carry)
            output.append(num)
            min_length -= 1
            if carry:
                output.append(carry)

        return "".join(sorted(output, reverse=True))


a = "11"
b = "1"
# a = "1010", b = "11"
if __name__ == "__main__":
    sol = Solution()
    print('a = "11", b = "1"')
    print(sol.addBinary(a, b))
