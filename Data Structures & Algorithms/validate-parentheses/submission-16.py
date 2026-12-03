class Solution:
    def isValid(self, s: str) -> bool:
        dict_p = {
            "[": "]", 
            "{" : "}", 
            "(" : ")"
            }
        stack = []

        for c in s:
            if c in dict_p.keys():
                stack.append(dict_p[c])
            elif not stack or c != stack.pop():
                return False
        return not stack