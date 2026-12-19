class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        length = len(temperatures)
        res = [0 for _ in range(length)]
        stack = []
        # 30 [] -> [30]
        # 38 [30] -> [] -> [38]
        # 30 [38] -> [38, 30]
        # 36 [38, 30] -> [38, 36]
        # 35 [38, 36] -> [38, 36, 35]
        # 40 [38, 36, 35] -> [38, 36] -> [38] -> [] -> [40]
        # 38 [40] -> [40, 28]
        for cur_idx in range(length):
            while len(stack) > 0 and temperatures[cur_idx] > temperatures[stack[-1]]:
                pre_idx = stack[-1]
                res[pre_idx] = cur_idx - stack.pop()
            stack.append(cur_idx)
            
        return res

