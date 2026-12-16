class Solution:
    def hammingWeight(self, n: int) -> int:
        # use Brian Kernighan's trick: n &= n - 1 clears the lowest set bit (1) of n on each step until n becomes 0.

        count = 0
        while n:
            n &= n - 1
            count += 1
        return count