class Solution:
    def checkValidString(self, s: str) -> bool:
        min_open = 0  # Minimum possible unmatched open brackets
        max_open = 0  # Maximum possible unmatched open brackets

        for char in s:
            if char == '(':
                min_open += 1
                max_open += 1
            elif char == ')':
                min_open -= 1
                max_open -= 1
            else:  # char == '*'
                min_open -= 1  # Treat as ')'
                max_open += 1  # Treat as '('

            # Over-closed check: too many ')'
            if max_open < 0:
                return False

            # min_open can never be lower than 0
            min_open = max(min_open, 0)

        # Valid if 0 open brackets is within the achievable range
        return min_open == 0