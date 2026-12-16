class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key=lambda x: x[1])
        arrow=1
        end = points[0][1]
        for point in points:
            if point[0]>end:
                arrow+=1
                end= point[1]
        return arrow
        