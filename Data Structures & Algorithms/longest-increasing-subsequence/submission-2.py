class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)

        dp = [1] * n

        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    # dp[i] stores the length of the longest strictly increasing subsequence that ends at index i
                    dp[i] = max(dp[i], dp[j] + 1)

            # print(f"Index {i}, nums[{i}] = {nums[i]}, dp = {dp}")

        return max(dp)