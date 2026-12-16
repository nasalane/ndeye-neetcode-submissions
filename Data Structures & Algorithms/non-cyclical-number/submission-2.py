class Solution:
    


    def isHappy(self, n: int) -> bool:

        def sumOfSquares(n):
            total = 0
            while n > 0:
                digit = n % 10
                total += digit ** 2
                n //= 10
            return total

        slow = n
        fast = sumOfSquares(n)

        while fast != 1 and slow != fast:
            slow = sumOfSquares(slow)
            fast = sumOfSquares(sumOfSquares(fast))

        return fast == 1