class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        length = len(temperatures)
        res = [0 for _ in range(length)]
        stack = []
        for cur_idx in range(length):
            while len(stack) > 0 and temperatures[cur_idx] > temperatures[stack[-1]]:
                pre_idx = stack.pop()
                res[pre_idx] = cur_idx - pre_idx
            stack.append(cur_idx)
            
        return res

