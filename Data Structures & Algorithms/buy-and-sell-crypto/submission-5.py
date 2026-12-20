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

#Note: profits doesn't need to be a list. profits can be an int that represents the max profit so far. Can use min and max to assign new buy and max profit variables, getting rid of the if/else statements. Finally, can just return the max profit variable.
