class Solution:
    def getAngle(self, s: str) -> float:
        # code here
        h, m = map(int, s.split(':'))

        hour_angle = (h % 12) * 30 + m * 0.5
        minute_angle = m * 6

        angle = abs(hour_angle - minute_angle)

        return min(angle, 360 - angle)