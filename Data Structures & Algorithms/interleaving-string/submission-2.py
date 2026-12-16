class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m, n = len(s1), len(s2)
        if m + n != len(s3):
            return False

        # The first loop fills the left edge of the table by checking if taking letters only from s1 can match the start of s3, stopping as soon as a letter does not match. The second loop fills the top edge the exact same way, except it checks if taking letters only from s2 can match the start of s3. The third loop fills the rest of the grid one row at a time: for each spot, it checks if matching the next letter of s3 from s1 works (using the cell above) or if matching it from s2 works (using the cell to the left), marking the spot true if either way succeeds.
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[0][0] = True

        for i in range(1, m + 1):
            dp[i][0] = dp[i - 1][0] and s1[i - 1] == s3[i - 1]

        for j in range(1, n + 1):
            dp[0][j] = dp[0][j - 1] and s2[j - 1] == s3[j - 1]

        # Grab the next letter of s3 that we're trying to build (c3). Check if we could get here by taking a letter from s1—meaning the spot right above us worked and its next letter matches c3 (from_s1)—or by taking a letter from s2, meaning the spot to our left worked and its next letter matches c3 (from_s2). If either path works, mark this spot as possible (dp[i][j]).
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                c3 = s3[i + j - 1]
                from_s1 = dp[i - 1][j] and s1[i - 1] == c3
                from_s2 = dp[i][j - 1] and s2[j - 1] == c3
                dp[i][j] = from_s1 or from_s2

        return dp[m][n]