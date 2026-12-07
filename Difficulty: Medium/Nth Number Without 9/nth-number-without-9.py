class Solution:
    def findNth(self, n: str) -> str:
        #code here
        n = int(n)
        ans = ""

        while n > 0:
            ans = str(n % 9) + ans
            n = n // 9

        return ans