class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)

        # Odd total cannot be divided equally
        if total % 2 != 0:
            return False

        target = total // 2

        dp = [False] * (target + 1)
        dp[0] = True

        for num in nums:
            # Traverse backwards to prevent reuse of num
            for s in range(target, num - 1, -1):
                # dp[s] means "a subset using elements processed so far can sum to s."
                dp[s] = dp[s] or dp[s - num]

        return dp[target]