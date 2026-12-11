class Solution:
    def nthEvenFibonacci (self, n):
        # code here 
        a, b = 0, 1
        count = 0

        while count < n:
            a, b = b, a + b

            if a % 2 == 0:
                count += 1

        return a