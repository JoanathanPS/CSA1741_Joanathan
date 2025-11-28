import heapq

def a_star(graph, start, goal, h):
    queue = [(0, start, [])]
    visited = set()
    
    while queue:
        cost, node, path = heapq.heappop(queue)
        if node in visited: continue
        visited.add(node)
        path = path + [node]
        
        if node == goal: return path
        
        for neighbor, weight in graph[node].items():
            if neighbor not in visited:
                new_cost = cost + weight
                heapq.heappush(queue, (new_cost + h[neighbor], neighbor, path))

graph = {
    'A': {'B': 1, 'C': 3}, 'B': {'A': 1, 'D': 1, 'E': 5},
    'C': {'A': 3, 'F': 2}, 'D': {'B': 1},
    'E': {'B': 5, 'F': 1}, 'F': {'C': 2, 'E': 1}
}
h = {'A': 5, 'B': 4, 'C': 3, 'D': 4, 'E': 2, 'F': 0}
print(a_star(graph, 'A', 'F', h))
