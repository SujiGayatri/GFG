class Solution:
    def isDisarium(self, n: int) -> bool:
        # code here
        total = 0

        for i, digit in enumerate(str(n), 1):
            total += int(digit) ** i

        return total == n