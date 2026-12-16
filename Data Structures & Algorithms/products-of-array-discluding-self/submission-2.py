class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l = len(nums)
        prefix = [1] * l
        suffix = [1] * l
        result = [1] * l

        for i in range(1, l):
            prefix[i] = prefix[i-1] * nums[i-1]

        for j in range(l-2, -1, -1):
            suffix[j] = suffix[j+1] * nums[j+1]

        for k in range(l):
            result[k] = prefix[k] * suffix[k]

        return result

        # O(n) space
        # O(n) time