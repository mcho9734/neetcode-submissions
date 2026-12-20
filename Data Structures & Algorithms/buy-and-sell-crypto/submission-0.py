class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        max_profit = 0

        for sell in range(1, len(prices)):
            for j in range(sell):
                if prices[j] < prices[sell] and prices[sell] - prices[j] > max_profit:
                    max_profit = prices[sell] - prices[j]
            
        return max_profit

