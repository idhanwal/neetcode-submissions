class Solution:
    def trap(self, height: List[int]) -> int:
        
        maxHeight = 0
        maxHieghtIndex = -1
        for i, h in enumerate(height):
            if h >= maxHeight:
                maxHeight = h
                maxHieghtIndex = i
        
        left = 0
        currMax = 0
        for ht in height[:maxHieghtIndex + 1]:
            if ht >= currMax:
                currMax = ht
            else:
                left += currMax - ht
        right = 0
        currMax = 0
        for ht in height[maxHieghtIndex:][::-1]:
            if ht >= currMax:
                currMax = ht
            else:
                right += currMax - ht
        return left + right
