class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m = len(text1)
        n = len(text2)

        dp = [[0] * (n + 1) for _ in range(m + 1)]
        # Each cell dp[i][j] holds the LCS length between the first i characters of text1 (text1[:i]) and the first j characters of text2 (text2[:j])

        # We compare every character in text1 with every character in text2.  
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                # If the characters are the same, we add that character to the previous best answer. 
                if text1[i-1] == text2[j-1]:
                    dp[i][j] = dp[i-1][j-1] + 1
                # If the characters are different, we ignore one character 
                # at a time and keep the option 
        # that gives the longer common subsequence.
                else:
                    dp[i][j] = max(
                        dp[i-1][j],
                        dp[i][j-1]
                    )

        return dp[m][n]