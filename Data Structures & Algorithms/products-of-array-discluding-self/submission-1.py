class Solution:
    # 先從左到右算「左邊的乘積」，再從右到左算「右邊的乘積」，同時乘上去
    # 1. [a,     b,     c,     d]
    # => [-bcd, a-cd, ab-d, abc-]
    # => [1,    a,    ab,   abc ] 自己左邊的數字乘積
    # => [bcd, cd,     d,    1  ] 自己右邊的數字乘積
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        left = [1] * n
        right = [1] * n
        for i in range(1, n):
            left[i] = nums[i-1] * left[i-1]
        
        for i in range(n-2, -1, -1):
            right[i] = nums[i+1] * right[i+1]

        res = [1] * n
        for i in range(n):
            res[i] = left[i] * right[i]

        return res
