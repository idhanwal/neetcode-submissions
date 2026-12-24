class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        counter = [[] for _ in range(len(nums) + 1)]

        for n, v in freq.items():
            counter[v].append(n)
        result = []
        for i in range(len(counter) - 1, 0, -1):
            for num in counter[i]:
                result.append(num)
                if len(result) == k:
                    return result      





