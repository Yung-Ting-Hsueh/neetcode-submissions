class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}
        # 取得每個數字的次數
        for num in nums:
            counter[num] = counter.get(num, 0) + 1
        
        # 進行 bucket sort，建立一個二維陣列存放
        # bucket[次數] = [數字, 數字]
        n = len(nums)
        buckets = [[] for _ in range(n+1)] 
        for num, cnt in counter.items():
            buckets[cnt].append(num)
        
        res = []
        # 從最多次數的 bucket 拿數字
        for i in range(n, 0, -1):
            for num in buckets[i]:
                res.append(num)
                # 如果收集到等於 k 數量的數字就結束
                if len(res) == k:
                    return res
        
        return res
            
