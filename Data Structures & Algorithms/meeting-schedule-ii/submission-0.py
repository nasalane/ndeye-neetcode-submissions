"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # To find the minimum number of rooms needed for Meeting Rooms II (LeetCode 253), you want the maximum number of meetings happening at the same time (peak concurrency).
        if not intervals:
            return 0

        starts = sorted(iv.start for iv in intervals)
        ends = sorted(iv.end for iv in intervals)

        s = e = 0
        rooms = 0
        max_rooms = 0

        while s < len(starts):
            if starts[s] < ends[e]:
                rooms += 1
                max_rooms = max(max_rooms, rooms)
                s += 1
            else:
                rooms -= 1
                e += 1

        return max_rooms