# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        buy = prices[0]
        for sell in prices[1:]:
            if buy < sell:
                # profit is here
                profit = max(profit, sell - buy)
            else:
                buy = sell
        return profit


prices = [7, 6, 4, 3, 1]

if __name__ == "__main__":
    sol = Solution()
    print(sol.maxProfit(prices))
