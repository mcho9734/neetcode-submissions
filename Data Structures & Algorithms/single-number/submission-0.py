class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        ans = 0
        for num in nums:
            ans ^= num
        return ans

#Note: Finding a lone element among pairs -> usually a sign for using XOR bitwise manipulation.
