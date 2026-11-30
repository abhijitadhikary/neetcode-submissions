class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        alphabet = [chr(idx) for idx in range(ord("A"), ord("Z")+1)]

        max_len = 0
        for c in alphabet:
            idx_l, idx_r = 0, 0
            mismatch_c = 0
            while idx_r < len(s):
                if c != s[idx_r]:
                    mismatch_c += 1
                while mismatch_c > k:
                    if s[idx_l] != c:
                        mismatch_c -= 1
                    idx_l += 1
                max_len = max(max_len, idx_r-idx_l+1)
                idx_r += 1
        return max_len