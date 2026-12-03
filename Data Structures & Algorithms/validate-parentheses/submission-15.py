class Solution:
    def isValid(self, s: str) -> bool:
        dict_p = {
            "]": "[", 
            "}": "{", 
            ")": "("
            }
        stack = []

        for c in s:
            if c in dict_p.values():
                stack.append(c)
            elif not stack or stack.pop() != dict_p[c]:
                return False
        return not stack