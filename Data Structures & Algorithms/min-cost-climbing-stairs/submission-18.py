class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        memo = {0: 0, 1: 0} #cost to climb to floor x.
        for i in range(2, len(cost) + 1):
            memo[i] = min(memo[i-1] + cost[i-1], memo[i-2] + cost[i-2])
        return memo[len(cost)]

#Note: Don't need to use a hashmap. Works the same way if list is used.
