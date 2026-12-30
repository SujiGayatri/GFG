class Solution:
    def sumOfFifthPowers(self, n: int) -> int:
        # code here
        total = 0
        for i in range(1, n + 1):
            total += i ** 5
        return total        