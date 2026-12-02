from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        idx_l = 0
        idx_r = 0

        deque_window = deque()
        list_window_max = []

        for idx_r in range(len(nums)):
            while deque_window and deque_window[-1][0] <= nums[idx_r]:
                deque_window.pop()
            deque_window.append((nums[idx_r], idx_r))
            if idx_r-idx_l+1 == k:
                list_window_max.append(deque_window[0][0])
                if idx_l == deque_window[0][1]:
                    deque_window.popleft()
                idx_l += 1
        return list_window_max