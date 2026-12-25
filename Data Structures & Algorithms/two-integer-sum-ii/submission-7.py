class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        for i, num in enumerate(numbers):

            l = i + 1
            r = len(numbers) - 1

            find = target - num

            while l <= r:
                m = (r + l) // 2

                if numbers[m] == find:
                    return [i + 1, m + 1]
                elif numbers[m] < find:
                    l = m + 1
                else:
                    r = m - 1
    