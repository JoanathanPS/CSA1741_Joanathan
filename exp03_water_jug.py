def water_jug(cap_x, cap_y, goal):
    queue = [(0, 0, [])]
    visited = set()

    while queue:
        x, y, path = queue.pop(0)
        if x == goal or y == goal:
            return path + [(x, y)]
        
        if (x, y) in visited: continue
        visited.add((x, y))

        states = [
            (cap_x, y), (x, cap_y), (0, y), (x, 0),
            (x - min(x, cap_y - y), y + min(x, cap_y - y)),
            (x + min(y, cap_x - x), y - min(y, cap_x - x))
        ]
        
        for nx, ny in states:
            queue.append((nx, ny, path + [(x, y)]))

for step in water_jug(4, 3, 2):
    print(step)
