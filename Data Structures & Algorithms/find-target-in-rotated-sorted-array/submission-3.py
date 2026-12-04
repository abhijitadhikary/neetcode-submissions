class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if nums[0] == target:
            return 0
        elif nums[-1] == target:
            return len(nums)-1

        idx_l = 0
        idx_r = len(nums) - 1

        while idx_l < idx_r:
            idx_m = (idx_l + idx_r) // 2

            if nums[idx_m] > nums[idx_r]:
                idx_l = idx_m + 1
            else:
                idx_r = idx_m
        
        def binary_search(idx_l, idx_r):
            while idx_l <= idx_r:
                idx_m = (idx_l + idx_r) // 2
                if nums[idx_m] == target:
                    return idx_m
                elif nums[idx_m] > target:
                    idx_r = idx_m-1
                else:
                    idx_l = idx_m+1
            return -1

        idx_min = idx_l

        if idx_min > 0 and nums[idx_min-1] >= target and nums[0] <= target:
            return binary_search(0, idx_min-1)
        else:
            return binary_search(idx_min, len(nums)-1)