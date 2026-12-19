class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # 找出最小的 k，可以在 h 小時內吃完香蕉
        # k 最小是 1，最大是最多的香蕉數
        # 所以要找出在 1 ~ max(piles) 之間最小的 k
        # 使得 sum(ceil(piles[i] / k)) < h

        # 找出最多的香蕉數
        max_banana = 0
        for banana in piles:
            if banana > max_banana:
                max_banana = banana
        
        left = 1
        right = max_banana
        min_k = 1000000000
        while left <= right:
            mid = (left + right) // 2
            total_hours = 0
            for banana in piles:
                total_hours += -(-banana // mid)
            
            # print(f"h:{h}, left:{left}, right:{right}, mid:{mid}, total_hours:{total_hours}")
            if total_hours > h:
                # 往右找
                left = mid + 1
            else: 
                # 往左找
                right = mid - 1
                if mid < min_k:
                    min_k = mid
        return min_k
            


