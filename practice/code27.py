class Solution:
    def graphColoring(self, adj, m):
        v = len(adj)
        colors = [0] * v  # 0 represents an uncolored vertex

        def is_safe(node, c):
            for neighbor in adj[node]:
                if colors[neighbor] == c:
                    return False
            return True

        def backtrack(node):
            # Base case: all vertices have been assigned a valid color
            if node == v:
                return True

            # Try assigning each color from 1 to m
            for c in range(1, m + 1):
                if is_safe(node, c):
                    colors[node] = c
                    if backtrack(node + 1):
                        return True
                    # Backtrack if this color does not lead to a valid coloring
                    colors[node] = 0

            return False

        return backtrack(0)
