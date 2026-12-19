class Solution:
    def maxArea(self, heights: List[int]) -> int:

        left = 0
        right = len(heights) - 1
        max_area = 0

        while left < right:
            length = right - left
            if heights[left] < heights[right]:
                height = heights[left]
                left += 1
            else:
                height = heights[right]
                right -=1
                
            area = length * height
            if area > max_area:
                max_area = area
        return max_area

        