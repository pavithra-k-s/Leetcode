class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x: x[1])

        prev_end = intervals[0][1]
        remove = 0

        for interval in intervals[1:]:
            if interval[0] < prev_end:
                remove += 1
            else:
                prev_end = interval[1]

        return remove