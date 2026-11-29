class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s: return 0
        if len(s) == 1: return 1
        idx_l = 0
        max_len = 0
        last_seen = dict()
        for idx_r in range(len(s)):
            if s[idx_r] in last_seen.keys():
                idx_l = max(last_seen[s[idx_r]] + 1, idx_l)
            max_len = max(max_len, idx_r - idx_l + 1)
            last_seen[s[idx_r]] = idx_r
        return max_len