class Solution:
	def diagonalSum(self, mat: list[list[int]]) -> int:
		# code here
        n = len(mat)
        total = 0

        for i in range(n):
            total += mat[i][i] + mat[i][n - i - 1]

        return total		