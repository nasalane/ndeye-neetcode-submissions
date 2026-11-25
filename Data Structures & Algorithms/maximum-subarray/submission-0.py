class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        currSum = maxSum = nums[0]
        n = len(nums)

        for i in range(1, n):
            currSum = max(currSum+nums[i], nums[i])
            maxSum = max(currSum, maxSum)

        return maxSum