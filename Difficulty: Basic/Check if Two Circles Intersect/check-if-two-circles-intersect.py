class Solution:
    def circleTouch(self, x1, y1, r1, x2, y2, r2):
        # code here
        d = (x2 - x1)**2 + (y2 - y1)**2
        return (r1 - r2)**2 <= d <= (r1 + r2)**2