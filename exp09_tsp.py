from itertools import permutations

def tsp(graph, start):
    nodes = list(graph.keys())
    nodes.remove(start)
    min_path, min_cost = [], float('inf')
    
    for p in permutations(nodes):
        path = [start] + list(p) + [start]
        cost = 0
        valid = True
        for i in range(len(path)-1):
            if path[i+1] in graph[path[i]]:
                cost += graph[path[i]][path[i+1]]
            else:
                valid = False; break
        if valid and cost < min_cost:
            min_cost, min_path = cost, path
            
    print(f"Path: {min_path}, Cost: {min_cost}")

graph = {
    'A': {'B': 10, 'C': 15, 'D': 20},
    'B': {'A': 10, 'C': 35, 'D': 25},
    'C': {'A': 15, 'B': 35, 'D': 30},
    'D': {'A': 20, 'B': 25, 'C': 30}
}
tsp(graph, 'A')
