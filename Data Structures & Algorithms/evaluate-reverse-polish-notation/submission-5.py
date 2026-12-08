class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = "+-*/"
        stack = []
        def process(num1, num2, op):
            num1 = int(num1)
            num2 = int(num2)

            if op == "+":
                return num1 + num2
            elif op == "-":
                return num1 - num2
            elif op == "*":
                return num1 * num2
            elif op == "/":
                return num1 / num2
        
        num_count = 0
        for token in tokens:
            if token in ops:
                num2 = stack.pop()
                num1 = stack.pop()
                stack.append(process(num1, num2, token))
            else:
                stack.append(token)
        return int(stack.pop())