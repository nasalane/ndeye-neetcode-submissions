class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # XOR all indices 0 through n with all elements in nums. Every present number pairs up with its matching index/value and cancels to 0, leaving only the missing number.
        missing = len(nums)
        for i, num in enumerate(nums):
            missing ^= i ^ num
        return missing