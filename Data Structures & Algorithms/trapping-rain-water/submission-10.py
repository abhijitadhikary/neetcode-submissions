class Solution:
    def trap(self, height: List[int]) -> int:
        total_trapped = 0
        list_max_left = []
        list_max_right = []

        max_left = -float("inf")
        max_right = -float("inf")

        for idx in range(len(height)):
            max_left = max(max_left, height[idx])
            list_max_left.append(max_left)
        
        for idx in range(len(height)-1, -1, -1):
            max_right = max(max_right, height[idx])
            list_max_right.append(max_right)
        
        list_max_right.reverse()

        for idx in range(1, len(height)-1):
            height_c = height[idx]
            height_left = list_max_left[idx]
            height_right = list_max_right[idx]

            max_heights_c = min(height_left, height_right)

            if height_c < max_heights_c:
                total_trapped += (max_heights_c - height_c)
        return total_trapped

        