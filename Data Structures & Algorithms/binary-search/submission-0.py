class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            # print(f"left: {left}, right:{right}, mid:{mid}")
            if target > nums[mid]: 
                # 在右邊
                left = mid + 1
            elif target < nums[mid]:
                # 在左邊
                right = mid - 1
            else:
                # 找到了
                return mid
            
        return -1