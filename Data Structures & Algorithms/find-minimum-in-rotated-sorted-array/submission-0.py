class Solution:
    # 正序的陣列：1, 2, ..., m, m+1, m+2, ..., m+n
    # rotated m 次後: m+1, m+2, ..., m+n, 1, 2, ..., m
    # 1. 若 mid 在 [m+1, m+n] 之間，i.e
      # m+1, m+2, ..., m+n-1, m+n, 1, 2, ..., m
      # left            mid                  right
      # 則 mid 的值會大於 right 的值，所以最小值在右邊。
    # 2. 若 mid 在 [m+n, m] 之間，i.e
      # m+1, m+2, ..., m+n, 1, 2, ..., k, k+1, ..., m
      # left                           mid         right
      # 則 mid 的值會小於 right 的值，所以最值在左邊
    # 透過 binary search，最終 mid 會是最小值
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        min_value = 1000
        while left <= right:
            mid = (left + right) // 2
            # print(f"right:{right}, left:{left}, mid:{mid}")
            print(f"left:{nums[left]}, mid:{nums[mid]}, right:{nums[right]}")
            if nums[mid] > nums[right]: # 最小值在右邊
                left = mid + 1
            else:   # 最小值在左邊
                right = mid - 1
                if nums[mid] < min_value:
                    min_value = nums[mid]
        return min_value
        