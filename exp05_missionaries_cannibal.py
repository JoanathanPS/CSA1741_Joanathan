def is_valid(m, c):
    return 0 <= m <= 3 and 0 <= c <= 3 and (m == 0 or m >= c) and (3-m == 0 or 3-m >= 3-c)

def solve():
    queue = [(3, 3, 1, [])]
    visited = set()
    
    while queue:
        m, c, b, path = queue.pop(0)
        if m == 0 and c == 0 and b == 0: return path + [(0, 0, 0)]
        
        if (m, c, b) in visited: continue
        visited.add((m, c, b))
        
        op = -1 if b == 1 else 1
        moves = [(1,0), (2,0), (0,1), (0,2), (1,1)]
        
        for dm, dc in moves:
            nm, nc, nb = m + op*dm, c + op*dc, 1-b
            if is_valid(nm, nc):
                queue.append((nm, nc, nb, path + [(m, c, b)]))

for step in solve(): print(step)
