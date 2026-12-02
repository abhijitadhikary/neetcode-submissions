from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        if not nums: return []
        elif len(nums) == 1: return nums
        idx_l = 0
        idx_r = k
        list_left_max = []
        list_right_max = []
        while idx_r < len(nums):
            list_left_max.append(nums[idx_l:idx_r])
            list_right_max.append(nums[idx_l:idx_r])
            idx_r += k
            idx_l += k
        list_left_max.append(nums[idx_l:idx_r])
        list_right_max.append(nums[idx_l:idx_r])

        for idx_block in range(len(list_left_max)):
            max_c = -float("inf")
            for idx in range(len(list_left_max[idx_block])):
                list_left_max[idx_block][idx] = max_c = max(list_left_max[idx_block][idx], max_c)
            
            max_c = -float("inf")
            for idx in range(len(list_right_max[idx_block])-1, -1, -1):
                list_right_max[idx_block][idx] = max_c = max(list_right_max[idx_block][idx], max_c)

        idx_l = 0
        idx_r = k-1
        list_max = []
        while idx_r < len(nums):
            list_max.append(max(list_left_max[idx_r//k][idx_r%k], list_right_max[idx_l//k][idx_l%k]))
            idx_l += 1
            idx_r += 1
            
        return list_max