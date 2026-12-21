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

#Note: memo being a field is not the best design choice. Can make a function inside climbStairs that does essentialy same thing, and put memo in climbStairs. Also, don't need ans variable. Can set memo[n] as we go and return it.
