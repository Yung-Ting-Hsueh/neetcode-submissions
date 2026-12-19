class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}
        # 取得每個數字的次數
        for num in nums:
            counter[num] = counter.get(num, 0) + 1
        
        # 進行 bucket sort
        n = len(nums)
        buckets = [[] for _ in range(n+1)] 
        for num, cnt in counter.items():
            buckets[cnt].append(num)
        
        res = []
        # k = 1 -> 0(n)
        # k = 3 -> 0(n) 1(n-1) 2(n-2)
        for i in range(n, 0, -1):
            for num in buckets[i]:
                res.append(num)
            
            if len(res) == k:
                return res
        
        return res
            
