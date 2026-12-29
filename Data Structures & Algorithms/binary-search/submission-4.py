class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def binary_search(nums: List[int], l: int, r: int, target: int) -> int:
            if l > r:
                return -1
            m = l + (r - l) // 2
            if nums[m] == target:
                return m
            elif nums[m] < target:
                return binary_search(nums, m+1, r, target)
            else:
                return binary_search(nums, l, r-1, target)
        return binary_search(nums, 0, len(nums)-1, target)

#Note: Recursive solution requires more space than iterative solution. Helper function is used so that indexes can be tracked.
