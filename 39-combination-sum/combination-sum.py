
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        # 1. We need to find ALL valid combinations,
        # so we use backtracking (DFS) to explore different choices.
        res = []

        # 2. Define our DFS state:
        # i     -> index where we can start choosing candidates
        # cur   -> current combination we're building
        # total -> sum of numbers currently in cur
        def dfs(i, cur, total):

            # 3. BASE CASE: We found a valid combination!
            # Save a COPY because cur will continue changing.
            if total == target:
                res.append(cur.copy())
                return

            # 4. BASE CASE: We exceeded the target.
            # This branch cannot produce a valid answer,
            # so stop exploring it.
            if total > target:
                return

            # 5. EXPLORE: Try every candidate starting from index i.
            # Starting from i prevents us from going backward
            # and generating duplicate combinations.
            for j in range(i, len(candidates)):

                # 6. CHOOSE: Add the current candidate.
                cur.append(candidates[j])

                # 7. EXPLORE: Continue DFS.
                # Use j instead of j + 1 because we CAN reuse
                # the same candidate multiple times.
                dfs(j, cur, total + candidates[j])

                # 8. UNCHOOSE: Remove the last candidate.
                # This lets us explore another possible combination.
                cur.pop()

        # 9. Start with:
        # index = 0, empty combination, sum = 0
        dfs(0, [], 0)

        return res
