class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = "+-*/"
        stack = []
        
        def process(num1, num2, op):
            if op == "+":
                return num1 + num2
            elif op == "-":
                return num1 - num2
            elif op == "*":
                return num1 * num2
            elif op == "/":
                return num1 / num2
        
        for token in tokens:
            if token in ops:
                num2 = stack.pop()
                num1 = stack.pop()
                stack.append(int(process(num1, num2, token)))
            else:
                stack.append(int(token))
        return stack.pop()