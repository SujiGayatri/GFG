class Solution:
	def countTriplet(self, arr):
		# code here
		from collections import Counter

        freq = Counter(arr)
        nums = sorted(freq.keys())
        count = 0

        for i in range(len(nums)):
            for j in range(i, len(nums)):
                a, b = nums[i], nums[j]

                if a == b and freq[a] < 2:
                    continue

                if a + b in freq:
                    count += 1
        return count