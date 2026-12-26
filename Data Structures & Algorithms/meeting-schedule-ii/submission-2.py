"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = sorted([o.start for o in intervals])
        end = sorted([o.end for o in intervals])
        res, count = 0, 0
        s, e = 0, 0
        while s < len(intervals):
            if start[s] < end[e]:
                count += 1
                s += 1
            else:
                count -= 1
                e += 1
            res = max(res, count)
        return res
                
        """intervals.sort(key = lambda o: o.start)
        count = 1
        prev = 1
        for i in range(1,len(intervals)):
            if intervals[i-1].end > intervals[i].start:
                prev += 1
            else:
                count += 1
            count = max(prev,count)
            
        return count"""