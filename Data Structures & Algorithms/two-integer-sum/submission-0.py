class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        keep = {}
        for i in range(len(nums)):
            num = nums[i]
            if keep.get(target - num) is None:
                keep[num] = i
            else:
                return [keep.get(target - num), i]
            

        