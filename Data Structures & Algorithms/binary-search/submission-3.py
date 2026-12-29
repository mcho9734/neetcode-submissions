class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        m = (l + r) // 2
        while l <= r:
            if nums[m] == target:
                return m
            elif nums[m] < target:
                l = m + 1
            else:
                r = m - 1
            m = (l + r) // 2
        return -1

#Note: Better to initialize m at the beginning of the loop. Then, dont need to initialize it before the while loop. Also, m = l + (r - l) // 2 is more optimal, as it avoids overflow error.
