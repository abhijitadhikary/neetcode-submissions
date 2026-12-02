from typing import List
from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        def is_valid():
            for k, v in dict_t.items():
                if dict_s[k] < v:
                    return False
            return True

        idx_l = 0
        idx_r = len(t) - 1
        dict_t = Counter(t)
        dict_s = Counter(s[:idx_r])

        window_min = ""
        len_min_window = 0
        idx_l_window = 0

        while idx_r < len(s):
            while not is_valid() and idx_r < len(s):
                dict_s[s[idx_r]] += 1
                idx_r += 1
            
            while is_valid():
                if len_min_window == 0 or idx_r-idx_l < len_min_window:
                    idx_l_window = idx_l
                    len_min_window = idx_r-idx_l

                dict_s[s[idx_l]] -= 1
                idx_l += 1
        return s[idx_l_window:idx_l_window+len_min_window]