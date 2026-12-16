class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        # Multiplying by 0 always yields "0"; exiting early avoids empty-string edge cases.
        if num1 == "0" or num2 == "0":
            return "0"

        m, n = len(num1), len(num2)
        # A product of m digits and n digits has at most m + n digits.
        # Index 0 is most significant (leftmost); index m + n - 1 is least significant (rightmost).
        res = [0] * (m + n)

        # Walk num1 right-to-left (from ones place toward higher place values).
        for i in range(m - 1, -1, -1):
            # Convert char digit at i into integer 0..9.
            d1 = ord(num1[i]) - ord("0")

            # Walk num2 right-to-left for each digit of num1.
            for j in range(n - 1, -1, -1):
                # Convert char digit at j into integer 0..9.
                d2 = ord(num2[j]) - ord("0")

                # Add any previously accumulated value/carry at the target ones slot (i + j + 1).
                total = res[i + j + 1] + d1 * d2

                # Store only the single digit (0..9) in the current slot.
                res[i + j + 1] = total % 10

                # Push the tens carry one slot left (i + j); may exceed 9 and normalize later.
                res[i + j] += total // 10

        # Advance past any unused leading zeros at the front of `res`.
        start = 0
        while start < len(res) and res[start] == 0:
            start += 1

        # Join the remaining integer digits into the final string product.
        return "".join(str(digit) for digit in res[start:])