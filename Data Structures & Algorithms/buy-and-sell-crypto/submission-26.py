class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        profit_c = 0
        profit_max = 0

        for idx in range(1, len(prices)):
            diff_c = prices[idx] - prices[idx-1]
            profit_c = max(0, profit_c + diff_c)
            profit_max = max(profit_max, profit_c)
        return profit_max


        

