class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def getTime(rate):
            totalTime = 0
            for p in piles:
                totalTime += math.ceil(float(p) / rate)
            return totalTime
        

        low = 1
        high = max(piles)
        res = high
        while low <= high:
            rate = (high + low) // 2
            time = getTime(rate)
            if time <= h:
                res = min(res, rate)
                high = rate - 1
            else:
                low = rate + 1
        return res



