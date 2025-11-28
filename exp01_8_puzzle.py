def solve_8_puzzle(start, goal):
    queue = [(start, [])]
    visited = {str(start)}
    
    while queue:
        state, path = queue.pop(0)
        if state == goal: return path + [state]
        
        idx = state.index(0)
        r, c = idx // 3, idx % 3
        
        for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < 3 and 0 <= nc < 3:
                new_state = list(state)
                new_idx = nr * 3 + nc
                new_state[idx], new_state[new_idx] = new_state[new_idx], new_state[idx]
                
                if str(new_state) not in visited:
                    visited.add(str(new_state))
                    queue.append((new_state, path + [state]))

start = [1, 2, 3, 4, 0, 5, 7, 8, 6]
goal = [1, 2, 3, 4, 5, 6, 7, 8, 0]
result = solve_8_puzzle(start, goal)

for step in result:
    print(step[:3])
    print(step[3:6])
    print(step[6:])
    print()
