class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        max_len = 0
        # [2, 20, 4, 10, 3, 5]
        # chain 1: 2, 3, 4, 5
        # chain 2: 10
        # chain 3: 20
        for num in seen:
            # 從起點開始算
            if num - 1 not in seen:
                n = num
                length = 1
                while n + 1 in seen:
                    length += 1
                    n += 1
            
                if length > max_len:
                    max_len = length
        return max_len
            
