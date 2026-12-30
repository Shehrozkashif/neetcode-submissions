class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
                
        h = set(nums)
        longest = 0

        for num in h:
            if num - 1 not in h:
                current = num
                length = 1

                while current + 1 in h:
                    current += 1
                    length += 1

                longest = max(longest, length)
        return longest




