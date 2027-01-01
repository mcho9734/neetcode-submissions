class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        memo = [0, 0]
        def climbStairs(cost: List[ind]) -> int:
            n = len(cost)
            if len(memo) <= n:
                memo.append(min(cost[n - 1] + climbStairs(cost[:n - 1]), cost[n - 2] + climbStairs(cost[:n - 2])))
            return memo[n]
        return climbStairs(cost)

#Note: Top-Down Solution
