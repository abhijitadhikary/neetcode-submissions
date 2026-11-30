from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        len_s1 = len(s1)
        dict_s1 = Counter(s1)
        dict_s2 = Counter(s2[:len_s1-1])

        for idx_l in range(len(s2)-len_s1+1):
            dict_s2[s2[idx_l+len_s1-1]] += 1
            if dict_s1 == dict_s2:
                return True
            dict_s2[s2[idx_l]] -= 1
        return False