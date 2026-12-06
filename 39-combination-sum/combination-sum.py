class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        #finding all combinations -> backtracking -> DFS 
        res = []
        #dfs(i,cur,total) Current combination we are building
        def dfs(i, cur, total):
            #edge case: where the list  total nums > target or less than target
            if total > target:
                return 
            #base case: if it equal to the target,save a copy because cur will continue to change
            if total == target:
                res.append(cur.copy()) 
                return 
            #Explore: continue not equal target: continue the recursive for the next cur, 
            for j in range(i, len(candidates)):
                cur.append(candidates[j])
                dfs(j, cur, total + candidates[j])
                cur.pop() #pop to explore another possible combinations
        dfs(0,[],0)
        return res