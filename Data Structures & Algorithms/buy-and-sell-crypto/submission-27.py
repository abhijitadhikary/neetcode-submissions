class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit_c = 0
        profit_max = 0

        for idx, (price_c, price_p) in enumerate(zip(prices[1:], prices[:-1]), start=1):
            profit_c = max(0, profit_c + price_c - price_p)
            profit_max = max(profit_max, profit_c)
        return profit_max
