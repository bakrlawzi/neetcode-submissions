class Solution:
    def maxArea(self, height: list[int]) -> int:
        i = 0
        j = len(height)-1
        max_number = 0
        while i<j:
            width = j-i
            if j>=0 and i<=len(height) and height[j]>=height[i]:
                heights = height[i]
                i+=1
            else:
                heights = height[j]
                j-=1
            max_number = max(max_number,heights*width)
            
        return max_number


