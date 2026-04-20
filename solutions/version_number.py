class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        min_len = len(version1)
        max_len = len(version2)
        interchanged = False
        if min_len > max_len:
            version1, version2 = version2, version1
            min_len, max_len = max_len, min_len
            interchanged = True

        pos_1 = 0
        pos_2 = 0
        # version1 = "1.01", version2 = "1.0.501"
        remove_leading_zero = True
        while pos_1 < min_len and pos_2 < max_len:
            # print(version1[pos_1], version2[pos_2])
            if version1[pos_1] == "." == version2[pos_2] or remove_leading_zero:
                if remove_leading_zero:
                    if version1[pos_1] == "0" == version2[pos_2]:
                        pos_1 += 1
                        pos_2 += 1
                    elif version2[pos_2] == "0":
                        pos_2 += 1
                    elif version1[pos_1] == "0":
                        pos_1 += 1
                    else:
                        remove_leading_zero = False
                    if pos_2 > max_len:
                        if version1[pos_1] == "1":
                            return -1 if interchanged else 1
                else:
                    pos_1 += 1
                    pos_2 += 1
                    remove_leading_zero = True
            elif version1[pos_1] == ".":
                if version2[pos_2] != "0":
                    if interchanged:
                        return 1
                    return -1
                pos_2 += 1

            elif version2[pos_2] == ".":
                if version1[pos_1] != "0":
                    if interchanged:
                        return -1
                    return 1
                pos_2 += 1

            elif version1[pos_1] > version2[pos_2]:
                if interchanged:
                    return -1
                return 1
            elif version1[pos_1] < version2[pos_2]:
                if interchanged:
                    return 1
                return -1
            else:
                pos_1 += 1
                pos_2 += 1

        while pos_2 < max_len:
            if version2[pos_2] == "." or version2[pos_2] == "0":
                pass
            else:
                return 1 if interchanged else -1
            pos_2 += 1

        return 0


version1 = "1"
version2 = "0"
if __name__ == "__main__":
    solution = Solution()
    print(solution.compareVersion(version1, version2))
