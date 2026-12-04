class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        idx_l = (sum(piles) + h - 1) // h
        idx_r = max(piles)

        while idx_l < idx_r:
            k = (idx_l + idx_r) // 2

            h_c = sum(((pile + k - 1) // k) for pile in piles)

            if h_c <= h:
                idx_r = k
            elif h_c > h:
                idx_l = k + 1
        return idx_l