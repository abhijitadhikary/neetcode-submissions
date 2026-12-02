from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        idx_l = 0
        idx_r = 0
        window_c = deque()
        list_len_max = []

        while idx_r < len(nums):
            while window_c and window_c[-1][0] <= nums[idx_r]:
                window_c.pop()
            window_c.append((nums[idx_r], idx_r))

            if idx_r - idx_l >= k-1:    
                list_len_max.append(window_c[0][0])
                if window_c[0][1] == idx_l:
                    window_c.popleft()

                idx_l += 1

            idx_r += 1
        return list_len_max