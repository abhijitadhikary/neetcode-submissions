class Solution:
    def isValid(self, s: str) -> bool:
        list_l = "[{("
        list_r = "]})"

        dict_p = {r:l for l, r in zip(list_l, list_r)}

        stack = []

        for c in s:
            if c in list_l:
                stack.append(c)
            elif not stack or stack.pop() != dict_p[c]:
                return False
        return not stack