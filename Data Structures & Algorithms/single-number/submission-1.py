class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # XOR all elements together. Identical numbers cancel out to 0, leaving the single element.
        res = 0
        for num in nums:
            res ^= num

        return res
        