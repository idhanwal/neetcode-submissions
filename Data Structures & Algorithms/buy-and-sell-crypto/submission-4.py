class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maximum = 0

        buy = prices[0]

        for p in prices[1:]:
            if p < buy:
                buy = p
            else:
                maximum = max(maximum, p - buy)
        
        return maximum