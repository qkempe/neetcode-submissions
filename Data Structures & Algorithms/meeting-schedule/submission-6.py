"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda x: x.start)
        if len(intervals) == 0:
            return True
        for i,a in enumerate(intervals):
            if i == len(intervals) - 1:
                return True
            if a.end > intervals[i+1].start:
                return False
        """lst = [o.end for o in intervals]
        if max(lst) == intervals[0].end:
            return False
        return True"""

