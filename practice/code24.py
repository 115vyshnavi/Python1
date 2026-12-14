from collections import deque

class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        V = len(adj)
        in_degree = [0] * V
        
        for i in range(V):
            for neighbor in adj[i]:
                in_degree[neighbor] += 1
                
        ways = [0] * V
        ways[u] = 1
        
        queue = deque([i for i in range(V) if in_degree[i] == 0])
        
        while queue:
            curr = queue.popleft()
            
            for neighbor in adj[curr]:
                ways[neighbor] += ways[curr]
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)
                    
        return ways[v]
