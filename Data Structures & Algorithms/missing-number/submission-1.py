class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        for i in range(len(nums)+1):
            if i not in nums:
                return i
#Note: i not in nums -> not efficient. Can achieve O(1) lookup time in this way if hashmap is used.
