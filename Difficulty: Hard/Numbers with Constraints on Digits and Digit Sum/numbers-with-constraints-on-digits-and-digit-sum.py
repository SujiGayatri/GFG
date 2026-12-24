class Solution:
    def bestNumbers(self, n, a, b, c, d):
        # code here
        
        MOD = 10**9 + 7
        c, d = str(c), str(d)

        if a == b:
            s = str(n * a)
            return int(c in s or d in s)

        fact = [1] * (n + 1)
        inv = [1] * (n + 1)

        for i in range(1, n + 1):
            fact[i] = fact[i - 1] * i % MOD

        inv[n] = pow(fact[n], MOD - 2, MOD)

        for i in range(n, 0, -1):
            inv[i - 1] = inv[i] * i % MOD

        ans = 0

        for i in range(n + 1):
            s = str(i * a + (n - i) * b)

            if c in s or d in s:
                count = fact[n] * inv[i] * inv[n - i]
                ans = (ans + count) % MOD

        return ans