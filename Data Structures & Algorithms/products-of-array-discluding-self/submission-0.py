class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        result = []
        pre = []
        suf = []

        # Prefix
        prefix = 1

        for num in nums:
            pre.append(prefix)
            prefix *= num

        # Suffix
        current = 1

        for i in range(len(nums) - 1, -1, -1):
            suf.append(current)
            current *= nums[i]

        suf.reverse()

        # Final result
        for i in range(len(nums)):
            result.append(pre[i] * suf[i])
        return result