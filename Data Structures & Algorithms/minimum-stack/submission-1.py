class MinStack:

    def __init__(self):
        self.stack = []
        
    def push(self, val: int) -> None:
        self.stack.append((val, min(self.stack[-1][1], val) if self.stack else val))

    def pop(self) -> None:
        if self.stack:
            return self.stack.pop()[0]
            
    def top(self) -> int:
        if self.stack:
            return self.stack[-1][0]

    def getMin(self) -> int:
        if self.stack:
            return self.stack[-1][1]
