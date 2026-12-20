class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        max_profit = 0

        for sell in range(1, len(prices)):
            for buy in range(sell):
                if prices[buy] < prices[sell] and prices[sell] - prices[buy] > max_profit:
                    max_profit = prices[sell] - prices[buy]
            
        return max_profit

#Note: Time complexity is O(n^2) because of nested for loops, which is not ideal. This is the "brute force" approach to the problem.
