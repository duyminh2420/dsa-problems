class Solution:
    def maxArea(self, height: list[int]) -> int:
        #find the max area can store, use the sliding window and max variables
        maxArea = 0
        l = 0
        r = len(height) - 1
        while l < r:
            area = min(height[l], height[r]) * (r - l)
            #track the maxArea
            maxArea = max(maxArea, area)
            #move forward by comparing the height so get the max Area with better height
            if height[l] <= height[r]:
                l += 1
            elif height[l] > height[r]:
                r -= 1
        return maxArea