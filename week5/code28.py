import sys

# Increase recursion depth for deep graphs on GeeksforGeeks
sys.setrecursionlimit(10**6)

class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        v = len(adj)
        # 0 = unvisited, 1 = visiting (in current recursion stack), 2 = visited
        state = [0] * v
        
        def dfs(node: int) -> bool:
            state[node] = 1
            
            for neighbor in adj[node]:
                if state[neighbor] == 1:
                    return True
                if state[neighbor] == 0 and dfs(neighbor):
                    return True
                    
            state[node] = 2
            return False
            
        for i in range(v):
            if state[i] == 0:
                if dfs(i):
                    return True
                    
        return False
