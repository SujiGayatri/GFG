class Solution:
    def primePairs(self, n):
        def isPrime(num):
            if num < 2:
                return False

            for i in range(2, int(num ** 0.5) + 1):
                if num % i == 0:
                    return False

            return True

        primes = []
        for i in range(2, n + 1):
            if isPrime(i):
                primes.append(i)

        result = []

        for p in primes:
            for q in primes:
                if p * q <= n:
                    result.extend([p, q])
                else:
                    break

        return result