from math import ceil
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        idx_l = (sum(piles) + h - 1) // h
        idx_r = max(piles)

        while idx_l <= idx_r:
            k = (idx_l + idx_r) // 2

            h_c = sum(ceil(pile/k) for pile in piles)

            if h_c <= h:
                min_k = k
                idx_r = k - 1
            elif h_c > h:
                idx_l = k + 1
        return min_k