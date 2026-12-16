class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2147483647
        INT_MIN = -2147483648

        def trunc_div_mod(num: int, den: int = 10):
            # Truncate toward zero like C/Java
            q = int(num / den)
            r = num - q * den
            return q, r

        rev = 0
        curr = x

        while curr != 0:
            curr, digit = trunc_div_mod(curr, 10)

            if rev > INT_MAX // 10 or (rev == INT_MAX // 10 and digit > 7):
                return 0
            if rev < int(INT_MIN / 10) or (rev == int(INT_MIN / 10) and digit < -8):
                return 0

            rev = rev * 10 + digit

        return rev