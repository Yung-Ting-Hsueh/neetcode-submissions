class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        nums = []
        for rows in matrix:
            nums += rows
        
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if target > nums[mid]:
                # 在右邊
                left = mid + 1
            elif target < nums[mid]:
                # 在左邊
                right = mid - 1
            else:
                 # 找到了
                 return True
        
        return False