class MinStack:

    def __init__(self):
        self.stack = []
        self.val_min = None

    def push(self, val: int) -> None:
        if self.stack:
            if val < self.val_min:
                self.stack.append(2 * val - self.val_min)
                self.val_min = val
            else:
                self.stack.append(val)    
        else:
            self.stack.append(val)
            self.val_min = val

    def pop(self) -> None:
        if self.stack:
            val_top = self.stack.pop()
            val_min_prev = self.val_min

            if val_top < val_min_prev:
                self.val_min = val_min_prev * 2 - val_top
                return val_min_prev
            else:
                return val_top

    def top(self) -> int:
        if self.stack:
            if self.stack[-1] < self.val_min:
                return self.val_min
            else:
                return self.stack[-1]        

    def getMin(self) -> int:
        if self.stack:
            return self.val_min


    
    def print(self):
        print(f"{self.stack = }\n{self.val_min = }\n\n")