"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        meetings: dict[int, int] = {} #{start: end}
        for interval in intervals:
            for start in meetings:
                if (interval.start < meetings[start] and interval.start >= start or
                interval.end > start and interval.end <= meetings[start]):
                    return False
            meetings[interval.start] = interval.end
        return True


#Notes: First attempt. Conditional is more complex than necessary. Hashmap is not necessary. Can just loop through the rest of the list in the nested for loop.
