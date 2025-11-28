def is_safe(graph, color, v, c):
    for i in range(len(graph)):
        if graph[v][i] and c == color[i]: return False
    return True

def solve(graph, m, color, v):
    if v == len(graph): return True
    for c in range(1, m + 1):
        if is_safe(graph, color, v, c):
            color[v] = c
            if solve(graph, m, color, v + 1): return True
            color[v] = 0
    return False

graph = [
    [0, 1, 1, 1], [1, 0, 1, 0],
    [1, 1, 0, 1], [1, 0, 1, 0]
]
color = [0] * 4
if solve(graph, 3, color, 0):
    print("Colors:", color)
else:
    print("No solution")
