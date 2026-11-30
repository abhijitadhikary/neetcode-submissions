from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        len_max = 0
        idx_l, idx_r = 0, 0
        dict_freq = defaultdict(int)

        while idx_r < len(s):
            dict_freq[s[idx_r]] += 1
            if idx_r-idx_l+1 - max(dict_freq.values()) <= k:
                len_max = max(len_max, idx_r-idx_l+1)
            else:
                while idx_l < idx_r and idx_r-idx_l+1 - max(dict_freq.values()) > k:
                    dict_freq[s[idx_l]] -= 1
                    idx_l += 1
            idx_r += 1
        return len_max