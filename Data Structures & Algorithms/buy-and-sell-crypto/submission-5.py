class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profits = [0]
        buy = prices[0]
        for i in range(1, len(prices)):
            if prices[i] < buy:
                buy = prices[i]
            else:
                profits.append(prices[i] - buy)
        return max(profit for profit in profits)