class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        idx_l = 1
        idx_r = len(nums) - 1

        while idx_l <= idx_r:
            idx_m = (idx_l + idx_r) // 2
            count_c = 0
            for num in nums:
                if num <= idx_m:
                    count_c += 1

            if count_c > idx_m:
                idx_r = idx_m - 1
            else:
                idx_l = idx_m + 1
        return idx_l