from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        def is_feasible(len_c):
            dict_freq = defaultdict(int)
            for idx in range(len_c-1):
                dict_freq[s[idx]] += 1
            
            for idx_l in range(len(s)-len_c+1):
                dict_freq[s[idx_l+len_c-1]] += 1
                if len_c - max(dict_freq.values()) <= k:
                    return True
                dict_freq[s[idx_l]] -= 1
            return False



        idx_l = 1
        idx_r = len(s)
        len_max = 0
        while idx_l <= idx_r:
            idx_mid = (idx_l + idx_r) // 2
            flag_feasible = is_feasible(idx_mid)
            if flag_feasible:
                len_max = max(len_max, idx_mid)
                idx_l = idx_mid + 1
            else:
                idx_r = idx_mid - 1
        return len_max