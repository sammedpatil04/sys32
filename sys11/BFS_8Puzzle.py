from collections import deque

# Convert 2D list to string
def to_string(board):
    return ''.join(str(x) for row in board for x in row)

# Generate next states by moving blank (0)
def get_neighbors(state):
    moves = {
        0:[1,3], 1:[0,2,4], 2:[1,5],
        3:[0,4,6], 4:[1,3,5,7], 5:[2,4,8],
        6:[3,7], 7:[4,6,8], 8:[5,7]
    }
    zero = state.index('0')
    result = []

    for m in moves[zero]:
        s = list(state)
        s[zero], s[m] = s[m], s[zero]
        result.append(''.join(s))

    return result

# BFS
def bfs(start, goal="123456780"):
    q = deque([start])
    visited = {start}
    parent = {start: None}

    while q:
        cur = q.popleft()

        if cur == goal:
            return parent

        for nxt in get_neighbors(cur):
            if nxt not in visited:
                visited.add(nxt)
                parent[nxt] = cur
                q.append(nxt)

    return None

# Build path
def get_path(parent, goal):
    path = []
    while goal:
        path.append(goal)
        goal = parent[goal]
    return path[::-1]

# MAIN
board = [list(map(int, input().split())) for _ in range(3)]
start = to_string(board)

parent = bfs(start)

if parent is None:
    print("No solution")
else:
    print("\nSolution Path:")
    for p in get_path(parent, "123456780"):
        print(p[0:3], p[3:6], p[6:9], "\n")


'''/*
Time Complexity = O(b^d)
where
b = branching factor (average possible moves ≈ 2–4, usually taken as 3)
d = depth of the solution (number of moves to reach goal, average ≈ 20–25)
So for 8-puzzle:
Time Complexity ≈ O(3^d)*/'''
# MODULES USED:
# - collections.deque : Used as a queue for BFS (fast append/pop)

# DATA STRUCTURES USED:
# - String  : To store board state like "123456780"
# - Set     : To store visited states (fast lookup)
# - Dict    : To store parent of each state for path reconstruction
# - Queue   : deque used for BFS
# - List    : For neighbors and path handling

# SIMPLE EXPLANATION OF CODE:
# 1. to_string() converts 3x3 board into a single string for easy comparison.
# 2. get_neighbors() returns all valid next states by swapping the blank tile (0).
# 3. bfs() performs Breadth-First Search until the goal "123456780" is found.
# 4. Each visited state stores its parent so final path can be reconstructed.
# 5. get_path() backtracks using parent dictionary to print the solution steps.
# 6. Main code takes 3x3 input, converts to string, runs BFS, and prints solution path.

# SAMPLE INPUT:
# 1 2 3
# 4 5 6
# 7 0 8

# SAMPLE OUTPUT:
# Solution Path:
# 123456708
# 123456780