class Solution:
    def findMin(self, nums: List[int]) -> int:
        idx_l = 0
        idx_r = len(nums) - 1

        while idx_l < idx_r:
            idx_m = (idx_l + idx_r + 1) // 2
            if nums[idx_m] < nums[idx_l]:
                idx_r = idx_m - 1
            else:
                idx_l = idx_m
        return nums[(idx_l + 1) % len(nums)]