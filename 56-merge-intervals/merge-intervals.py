class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        #merge overlapping intervals that covers all the interval input -> greedy intervals, keeping the best and not look back
        #sorting by the start
        intervals.sort(key=lambda x: x[0])
        if not intervals:
            return []
        res = [intervals[0]]
        #need to sort the intervals 
        for i in range(1, len(intervals)):
            #compare the current interval with last merged interval
            if intervals[i][0] <= res[-1][1]:
                res[-1][1] = max(res[-1][1], intervals[i][1])
            else:
                res.append(intervals[i])

            # #edge case: if the intervals is completely covers, then get the bigger one:
            # if intervals[i][0] <= intervals[i+1][0] and intervals[i][1] <= intervals[i+1][1]
            #     res.append([intervals[i+1][0], intervals[i+1][1]])

            # if intervals[i+1][0] <= intervals[i][1]:
            #     res.append([intervals[i][0], intervals[i+1][1]]) 
        return res 
        #how to merge: if it is overlap: [start1, end1] [start2, end2] which is start2 <= end1, merge with the new intervals [start1, end2]
        #else: if it is not overlap, move to the next one [start3, end3]


            