class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s: return 0
        if len(s) == 1: return 1
        
        freq = dict()
        idx_l = 0
        len_max = 0
        for idx_r in range(len(s)):
            freq[s[idx_r]] = freq.get(s[idx_r], 0) + 1

            while freq[s[idx_r]] > 1:
                freq[s[idx_l]] -= 1
                idx_l += 1
            len_max = max(len_max, idx_r - idx_l + 1)
        return len_max