from collections import deque

def is_valid(state):
    m, c, b = state
    if m < 0 or c < 0 or m > 3 or c > 3:
        return False
    if m > 0 and m < c:
        return False
    if (3 - m) > 0 and (3 - m) < (3 - c):
        return False
    return True

def get_neighbors(state):
    m, c, b = state
    neighbors = []
    moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]
    
    for dm, dc in moves:
        if b == 1:
            new_state = (m - dm, c - dc, 0)
        else:
            new_state = (m + dm, c + dc, 1)
        
        if is_valid(new_state):
            neighbors.append(new_state)
    return neighbors

def solve():
    start_state = (3, 3, 1)
    goal_state = (0, 0, 0)
    queue = deque([(start_state, [])])
    visited = set([start_state])

    while queue:
        current_state, path = queue.popleft()
        if current_state == goal_state:
            return path + [goal_state]

        for neighbor in get_neighbors(current_state):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [current_state]))

solution = solve()
for step in solution:
    print(step)