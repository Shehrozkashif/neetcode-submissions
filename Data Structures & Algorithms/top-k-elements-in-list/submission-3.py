class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        result = []
        groups = {}

        for num in nums:
            if num in groups:
                groups[num] += 1
            else:
                groups[num] = 1

        sorted_nums = sorted(groups, key=groups.get, reverse=True)

        return sorted_nums[:k]

        