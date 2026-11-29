class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float("inf")
        profit_max = 0
        for price in prices:
            min_price = min(min_price, price)
            profit_max = max(profit_max, price - min_price)
        return profit_max