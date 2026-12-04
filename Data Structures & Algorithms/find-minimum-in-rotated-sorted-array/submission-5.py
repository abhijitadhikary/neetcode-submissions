class Solution:
    def findMin(self, nums: List[int]) -> int:
        if nums[0] <= nums[-1]:
            return nums[0]
        idx_l = 0
        idx_r = len(nums) - 1
        
        while idx_l < idx_r:
            idx_m = (idx_l + idx_r) // 2
            if nums[idx_m] > nums[idx_r]:
                idx_l = idx_m + 1
            else:
                idx_r = idx_m
        return nums[idx_l]