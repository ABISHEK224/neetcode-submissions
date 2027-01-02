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

        for i in range(len(intervals)-1):
            start1 = intervals[i].start
            end1=intervals[i].end

            start2 = intervals[i+1].start
            end2 = intervals[i+1].end

            if start1 < end2 and start2 <end1 :
                return False
        return True






