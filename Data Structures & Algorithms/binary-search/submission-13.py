class Solution:
    def search(self, nums: List[int], target: int) -> int:

        def binary_search(idx_l, idx_r):
            if idx_l > idx_r: return -1

            idx_m = (idx_l+idx_r) // 2
            if nums[idx_m] == target:
                return idx_m
            elif nums[idx_m] > target:
                return binary_search(idx_l, idx_m-1)
            else:
                return binary_search(idx_m+1, idx_r)

        return binary_search(0, len(nums)-1)
        

        