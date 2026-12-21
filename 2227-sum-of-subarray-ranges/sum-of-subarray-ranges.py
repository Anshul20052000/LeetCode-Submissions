class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        tot = 0
        min_val = max_val = 0
        for i in range(n-1):
            min_val = max_val = nums[i]
            for j in range(i+1, n):
                min_val = min(min_val, nums[j])
                max_val = max(max_val, nums[j])
                tot += (max_val - min_val)
        return tot