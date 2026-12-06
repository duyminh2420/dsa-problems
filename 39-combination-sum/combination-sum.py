class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        #finding all combinations -> backtracking -> DFS 
        res = []
        #dfs(i,cur,total) -> [2,2], [2]-> look for the next one
        def dfs(i, cur, total):
            #edge case: where the list  total nums > target or less than target
            if total > target:
                return 
            #base case: if it equal to the target, append it to th result, update i 
            if total == target:
                res.append(cur.copy()) 
                return 
            #continue not equal target: continue the recursive for the next cur, 
            for j in range(i, len(candidates)):
                cur.append(candidates[j])
                dfs(j, cur, total + candidates[j])
                cur.pop()
        dfs(0,[],0)
        return res