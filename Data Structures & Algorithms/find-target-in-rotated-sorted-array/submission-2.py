class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            
            if nums[mid] > nums[right]:
                # 中間的數字比右邊大: [4,5,6,7,0,1,2]
                # 左邊是單調遞增的數字
                if nums[left] <= target and target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                # 中間的數字比右邊小: [7,8,0,1,2,3]
                # 右邊是單調遞增的數字
                if nums[mid] < target and target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1