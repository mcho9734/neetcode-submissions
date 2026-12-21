class Solution:

    memo = {}
    def climbStairs(self, n: int) -> int:
        ans = 1
        if n <= 1:
            return ans
        if n in self.memo:
            ans = self.memo[n]
        else:
            ans = self.climbStairs(n-1) + self.climbStairs(n-2)
        self.memo[n] = ans
        return ans