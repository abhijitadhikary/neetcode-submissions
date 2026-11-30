from collections import defaultdict
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        len_s1 = len(s1)
        dict_s1 = defaultdict(int)
        dict_s2 = defaultdict(int)

        for idx in range(len_s1):
            dict_s1[s1[idx]] += 1
            if idx < len_s1-1:
                dict_s2[s2[idx]] += 1

        def check(d1, d2):
            for k in d1.keys():
                if d1[k] != d2[k]:
                    return False
            return True

        for idx_l in range(len(s2)-len_s1+1):
            dict_s2[s2[idx_l+len_s1-1]] += 1
            if check(dict_s1, dict_s2):
                return True
            dict_s2[s2[idx_l]] -= 1
        return False