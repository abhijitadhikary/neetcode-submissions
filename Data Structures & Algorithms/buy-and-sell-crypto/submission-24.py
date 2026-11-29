class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        list_min = []
        min_c = float("inf")

        for price in prices:
            min_c = min(min_c, price)
            list_min.append(min_c)
        
        max_profit = 0
        for price, min_price in zip(prices, list_min):
            max_profit = max(max_profit, price - min_price)
        return max_profit
        