class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s: return 0
        if len(s) == 1: return 1

        idx_l = 0
        seen = set()
        len_max = 0
        for idx_r in range(len(s)):
            if s[idx_r] not in seen:
                seen.add(s[idx_r])
                len_max = max(len_max, len(seen))
            else:
                while s[idx_l] != s[idx_r]:
                    seen.remove(s[idx_l])
                    idx_l += 1
                idx_l += 1
        return len_max