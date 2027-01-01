class Solution:
    def goodNumbers(self, l, r, d):
        # code here
        result = []

        for num in range(l, r + 1):
            if str(d) in str(num):
                continue

            temp = num
            total = temp % 10
            temp //= 10
            good = True

            while temp > 0:
                digit = temp % 10

                if digit <= total:
                    good = False
                    break

                total += digit
                temp //= 10

            if good:
                result.append(num)

        return result        