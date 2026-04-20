# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:


def isBadVersion(version: int) -> bool:
    return True


class Solution:
    def firstBadVersion(self, n: int) -> int:
        # https://leetcode.com/problems/first-bad-version/
        version = 0
        left = 0
        right = n
        while left <= right:
            mid = (left + right) // 2
            if isBadVersion(mid):
                version = mid
                right = mid - 1
            else:
                left = mid + 1
        return version
