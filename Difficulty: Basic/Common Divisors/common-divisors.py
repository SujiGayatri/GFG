from math import gcd
class Solution:
    def commDiv(self, a, b):
        # code here 
        g = gcd(a, b)
        count = 0
        i = 1
        while i * i <= g:
            if g % i == 0:
                if i == g // i:
                    count += 1
                else:
                    count += 2
            i += 1

        return count