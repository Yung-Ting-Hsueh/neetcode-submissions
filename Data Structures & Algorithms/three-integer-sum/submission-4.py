class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sort_nums = sorted(nums)
        res = []

        for i, num in enumerate(sort_nums):
            # 如果 num 跟前一個數字一樣，就不用跑，因為結果會重複
            if i > 0 and num == sort_nums[i-1]:
                continue

            left = i + 1
            right = len(sort_nums) - 1
            while left < right:
                total = sort_nums[left] + sort_nums[right] + num
                if total > 0:
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    # 記錄下來
                    res.append([sort_nums[left], sort_nums[right], num ])
                    # 網內(往左往右)移動一步
                    right -= 1
                    left += 1
                    # 如果往左移後的數字跟前一個一樣，就在移一個
                    while sort_nums[right] == sort_nums[right+1] and left < right:
                        right -= 1
                    # 如果往右移後的數字跟前一個一樣，就在移一個
                    while sort_nums[left] == sort_nums[left-1] and left < right:
                        left += 1
        
        return res