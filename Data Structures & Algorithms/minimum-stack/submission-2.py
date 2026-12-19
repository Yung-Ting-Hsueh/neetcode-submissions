class MinStack:

    def __init__(self):
        self.stack = []
        self.prev_min = []
        self.minimum = float('inf')
        
    def push(self, val: int) -> None:
        if val <= self.minimum:
            # 記錄前一個最小值
            self.prev_min.append(self.minimum)
            self.minimum = val
        # 把 val 塞到 list 
        self.stack.append(val)
        
    def pop(self) -> None:
        if self.stack[-1] == self.minimum:
            self.minimum = self.prev_min.pop()
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minimum
        
