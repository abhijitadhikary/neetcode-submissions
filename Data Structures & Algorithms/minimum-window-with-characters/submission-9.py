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
        idx_r = len(t)-1

        dict_t = Counter(t)
        dict_s = Counter(s[:idx_r])

        window_min = ""

        while idx_r < len(s):
            while not is_valid() and idx_r < len(s):
                dict_s[s[idx_r]] += 1
                idx_r += 1

            if is_valid():
                if window_min == "":
                    window_min = s[idx_l:idx_r]
                else:
                    if len(s[idx_l:idx_r]) < len(window_min):
                        window_min = s[idx_l:idx_r]

            while is_valid():
                dict_s[s[idx_l]] -= 1
                idx_l += 1

                if idx_l + len(t) >= idx_r:
                    break
            
            if is_valid():                
                if window_min == "":
                    window_min = s[idx_l:idx_r]
                else:
                    if len(s[idx_l:idx_r]) < len(window_min):
                        window_min = s[idx_l:idx_r]
            else:
                idx_l -= 1
                dict_s[s[idx_l]] += 1
                if is_valid():                                    
                    if window_min == "":
                        window_min = s[idx_l:idx_r]
                    else:
                        if len(s[idx_l:idx_r]) < len(window_min):
                            window_min = s[idx_l:idx_r]
                
                dict_s[s[idx_l]] -= 1
                idx_l += 1
        return window_min