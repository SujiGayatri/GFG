from math import isqrt
class Solution:
    def threeDivisors(self, queries: list[int]) -> list[int]:
        # code here
        limit = isqrt(max(queries))

        prime = [True] * (limit + 1)
        prime[0] = prime[1] = False

        for i in range(2, isqrt(limit) + 1):
            if prime[i]:
                for j in range(i * i, limit + 1, i):
                    prime[j] = False

        prefix = [0] * (limit + 1)

        for i in range(1, limit + 1):
            prefix[i] = prefix[i - 1] + int(prime[i])

        return [prefix[isqrt(n)] for n in queries]