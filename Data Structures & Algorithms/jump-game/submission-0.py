class Solution:
    def canJump(self, nums: List[int]) -> bool:
        maxReachIdx = 0

        for i in range(len(nums)):
            if i > maxReachIdx:
                return False

            maxReachIdx = max(maxReachIdx, nums[i] + i)

            if maxReachIdx >= len(nums) - 1:
                return True

        return True