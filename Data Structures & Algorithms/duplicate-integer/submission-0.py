class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(nums) < 2:
            return False
        items = {}
        for i in range(len(nums)):
            if items.get(nums[i]) is not None:
                return True 
            items[nums[i]] = 1
        return False