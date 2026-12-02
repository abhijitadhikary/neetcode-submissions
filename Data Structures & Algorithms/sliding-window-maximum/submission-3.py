import heapq
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        if not nums: return []
        if len(nums) == 1: return nums

        idx_l = 0
        idx_r = k-1
        
        heap_window = [(-num, idx) for idx, num in enumerate(nums[:k-1])]
        heapq.heapify(heap_window)
        list_max = []

        while idx_r < len(nums):
            heapq.heappush(heap_window, (-nums[idx_r], idx_r))
            list_max.append(-heap_window[0][0])
            while heap_window and heap_window[0][1] <= idx_l:
                heapq.heappop(heap_window)
            idx_l += 1
            idx_r += 1
        return list_max