class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        len_max = 0
        idx_l, idx_r = 0, 0
        dict_freq = {}
        freq_max_c = 0

        while idx_r < len(s):
            val_c = dict_freq[s[idx_r]] = dict_freq.get(s[idx_r], 0) + 1
            freq_max_c = max(val_c, freq_max_c)
            if idx_r-idx_l+1 - freq_max_c <= k:
                len_max = max(len_max, idx_r-idx_l+1)
            else:
                while idx_l < idx_r and idx_r-idx_l+1 - freq_max_c > k:
                    dict_freq[s[idx_l]] -= 1
                    idx_l += 1
            idx_r += 1
        return len_max