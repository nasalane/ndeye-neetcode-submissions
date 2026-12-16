class Solution:
    def longestPalindrome(self, s: str) -> str:
        res_idx, res_len = 0, 0
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        start, max_len = 0, 1

        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                # The outer letters at i and j match, AND the substring is at most 3 characters long (so there is nothing inside to fail) OR the inside part s[i+1 : j] is already known to be a palindrome.
                if s[i] == s[j] and (j - i <= 2 or dp[i + 1][j - 1]):
                    # dp[i][j] as whether s[i : j + 1] is a palindrome.
                    dp[i][j] = True
                    length = j - i + 1
                    if length > max_len:
                        start = i
                        max_len = length

        return s[start : start + max_len]
        