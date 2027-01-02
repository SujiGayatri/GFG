import math
class Solution:
    def sumOfSeries(self, n, a, b):
        # code here
        mod = 10**9 + 7

        def findSum(x):
            k = n // x
            return x * k * (k + 1) // 2

        lcm = (a * b) // math.gcd(a, b)

        return (findSum(a) + findSum(b) - findSum(lcm)) % mod       