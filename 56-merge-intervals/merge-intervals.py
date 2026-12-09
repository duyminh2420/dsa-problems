class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        #we use sorting the intervals and greedy to keep the best
        #we will have res [[start1,end1], [start2, end2]] example [1,3] [2,4]
        intervals.sort(key=lambda x: (x[0], x[1]))
        #edge case: if the intervals is empty
        if not intervals:
            return []
        #append the first intervals to res list
        res = [intervals[0]]
        for i in range(1, (len(intervals))):
            #check to see if the start res intervals < ending of res intervals: overlap
            if intervals[i][0] <= res[-1][1]:
                #merge:
                res[-1][1] = max(res[-1][1], intervals[i][1])
            else:
                #not overlap:
                res.append(intervals[i])
        return res

        



            