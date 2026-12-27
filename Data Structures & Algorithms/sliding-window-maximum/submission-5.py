class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        monoStack = deque()

        res = []

        l = 0
        for r in range(len(nums)):
            while monoStack and monoStack[-1] < nums[r]:
                monoStack.pop()
            monoStack.append(nums[r])

            if r >= k - 1:
                res.append(monoStack[0])
                if monoStack[0] == nums[l]:
                    monoStack.popleft()
                l += 1
        return res