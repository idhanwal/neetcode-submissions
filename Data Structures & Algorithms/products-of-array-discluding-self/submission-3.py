class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        prod = 1

        res = []

        for num in nums:
            res.append(prod)
            prod = prod * num
        prod = 1
        for i in range(len(nums) - 1, -1, -1):

            res[i] = res[i] * prod
            prod = prod * nums[i]
        
        return res
