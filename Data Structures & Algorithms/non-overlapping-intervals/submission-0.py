class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # To minimize the number of intervals removed so the rest don't overlap , sort intervals by end ascending and greedily keep the interval that finishes earliest whenever an overlap happens.
        if not intervals:
            return 0

        intervals.sort(key=lambda x: x[1])
        prev_end = intervals[0][1]
        removals = 0

        for start, end in intervals[1:]:
            if start < prev_end:
                removals += 1
            else:
                prev_end = end

        return removals