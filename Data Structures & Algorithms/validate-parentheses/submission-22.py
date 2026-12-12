class Solution:
    def isValid(self, s: str) -> bool:
        brackets = "({[]})"
        pairs = {c: o for (o, c) in zip(brackets[:3], brackets[-1:2:-1])}
        stack = []

        for c in s:
            if stack and c in pairs.keys() and pairs[c] == stack[-1]:
                stack.pop()
            else:
                stack.append(c)
        return not stack