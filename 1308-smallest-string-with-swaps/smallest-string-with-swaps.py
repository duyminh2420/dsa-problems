
### Solution 1 - DFS
class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        """
        :type s: str
        :type pairs: List[List[int]]
        :rtype: str
        """
        from collections import defaultdict
        d = defaultdict(list)
        s = list(s)
        visited = [False for _ in range(len(s))]

        for source, destination in pairs:
            d[source].append(destination)
            d[destination].append(source)

        def dfs(s, i, chars, indices):
            if visited[i]:
                return
            chars.append(s[i])
            indices.append(i)
            visited[i] = True

            for neigh in d[i]:
                dfs(s, neigh, chars, indices)

        for i in range(len(s)):
            if not visited[i]:
                chars = []
                indices = []

                dfs(s, i, chars, indices)
                chars = sorted(chars)
                indices = sorted(indices)
                for c, i in zip(chars, indices):
                    s[i] = c

        return "".join(s)

### Solution 2 - Union Find

class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        """
        :type s: str
        :type pairs: List[List[int]]
        :rtype: str
        """
        from collections import defaultdict

        s = list(s)
        nodes = [i for i in range(len(s))]
        size = [1 for i in range(len(s))]

        def find(x):
            if x == nodes[x]:
                return x
            nodes[x] = find(nodes[x])
            return nodes[x]

        def union(x, y):
            rootx = find(x)
            rooty = find(y)
            if rootx != rooty:
                nodes[rooty] = rootx

        for e1, e2 in pairs:
            union(e1, e2)

        rootToComponent = defaultdict(list)

        for i in range(len(s)):
            root = find(i)
            rootToComponent[root].append(i)

        for k, indices in rootToComponent.items():
            chars = []
            for i in indices:
                chars.append(s[i])
            chars = sorted(chars)

            for c, i in zip(chars, indices):
                s[i] = c

        return "".join(s)