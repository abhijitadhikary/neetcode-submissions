from typing import List
from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        idx_l = 0
        idx_r = 0
        dict_t = Counter(t)
        dict_s = Counter()

        need = len(dict_t)
        have = 0

        len_min_window = 0
        idx_l_min_window = 0

        while idx_r < len(s):
            while have < need and idx_r < len(s):
                dict_s[s[idx_r]] += 1
                if dict_s[s[idx_r]] == dict_t[s[idx_r]]:
                    have += 1
                idx_r += 1
            while have == need:
                if len_min_window == 0 or len(s[idx_l:idx_r]) < len_min_window:
                    idx_l_min_window = idx_l
                    len_min_window = len(s[idx_l:idx_r])
                if dict_s[s[idx_l]] == dict_t[s[idx_l]]:
                    have -= 1
                dict_s[s[idx_l]] -= 1
                idx_l += 1
        return s[idx_l_min_window:idx_l_min_window+len_min_window]