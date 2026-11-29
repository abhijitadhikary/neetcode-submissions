class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s: return 0
        if len(s) == 1: return 1
        
        seen = dict()

        len_max = 0
        len_cur = 0

        for idx_r in range(len(s)):
            prev_idx = seen.get(s[idx_r], -1)
            len_cur = min(len_cur+1, idx_r-prev_idx)
            len_max = max(len_max, len_cur)
            seen[s[idx_r]] = idx_r
        return len_max