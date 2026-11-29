class Solution:
    def trap(self, height: List[int]) -> int:
        idx_l = 1
        idx_r = len(height)-2
        h_l_max = height[0]
        h_r_max = height[-1]

        total_trapped = 0

        while idx_l <= idx_r:
            if h_r_max > h_l_max:
                if height[idx_l] < h_l_max:
                    total_trapped += (h_l_max -  height[idx_l])
                else:
                    h_l_max = height[idx_l]
                idx_l += 1
            else:
                if height[idx_r] < h_r_max:
                    total_trapped += (h_r_max - height[idx_r])
                else:
                    h_r_max = height[idx_r]
                idx_r -= 1
        return total_trapped