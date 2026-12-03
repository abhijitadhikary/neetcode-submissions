class Solution:
    def isValid(self, s: str) -> bool:
        list_l = "[{("
        list_r = "]})"

        dict_p = {r:l for l, r in zip(list_l, list_r)}

        stack = []

        for c in s:
            if c in list_l:
                stack.append(c)
            else:
                if stack and stack[-1] == dict_p[c]:
                    stack.pop()
                else:
                    return False
        if len(stack) != 0:
            return False
        return True