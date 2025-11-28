'''A* selects the next node using:
f(n) = g(n) + h(n)'''

import heapq

def astar(graph, heuristic, start, goal):
    pq = []  # priority queue
    heapq.heappush(pq, (0, start))
    
    g = {node: float('inf') for node in graph}
    g[start] = 0
    
    parent = {start: None}
    
    while pq:
        f, current = heapq.heappop(pq)

        if current == goal:
            return parent
        
        for neighbor, cost in graph[current]:
            new_g = g[current] + cost

            if new_g < g[neighbor]:
                g[neighbor] = new_g
                f = new_g + heuristic[neighbor]
                parent[neighbor] = current
                heapq.heappush(pq, (f, neighbor))

    return None

def build_path(parent, goal):
    path = []
    while goal:
        path.append(goal)
        goal = parent[goal]
    return path[::-1]

# USER INPUT
n = int(input("Enter number of nodes: "))
graph = {}

print("Enter node names:")
nodes = input().split()

for node in nodes:
    graph[node] = []

e = int(input("Enter number of edges: "))
print("Enter edges (u v cost):")
for _ in range(e):
    u, v, c = input().split()
    c = int(c)
    graph[u].append((v, c))

heuristic = {}
print("Enter heuristic for each node:")
for node in nodes:
    heuristic[node] = int(input(f"h({node}) = "))

start = input("Enter start node: ")
goal = input("Enter goal node: ")

parent = astar(graph, heuristic, start, goal)

if parent:
    path = build_path(parent, goal)
    print("A* Path:", " -> ".join(path))
else:
    print("No path found.")


'''Enter number of nodes: 5
Enter node names:
A B C D E
Enter number of edges: 6
A B 1
A C 4
B D 2
C D 1
D E 3
B E 7
Enter heuristic:
h(A)=7
h(B)=6
h(C)=4
h(D)=2
h(E)=0
Start: A
Goal: E


Time Complexity
Worst Case
Time=O(b^d)
b = branching factor
d = depth of optimal solution


Best Case
Time=O(d)

Space Complexity
Worst Case
Space=O(b^d)'''
# -------------------------------------------------------------------------
# NOTE FOR EXTERNAL EXAM (A* Algorithm Implementation)
# -------------------------------------------------------------------------
# This program implements the A* Search Algorithm.
# A* is used to find the shortest path between a START and GOAL node.
#
# A* Formula:
#     f(n) = g(n) + h(n)
# where,
#     g(n) = actual cost from start to current node
#     h(n) = heuristic (estimated cost from current node to goal)
#     f(n) = total estimated cost
#
# MODULE USED:
# - heapq : to implement a Priority Queue for selecting the node with
#           the smallest f(n). A* always expands the lowest f(n) first.
#
# DATA STRUCTURES USED:
# - graph (dict)     : stores nodes and their neighbors with edge costs
# - heuristic (dict) : stores heuristic value for each node
# - priority queue   : to pick best next node based on f(n)
# - parent (dict)    : used to reconstruct the final path
# - g (dict)         : stores best known cost to reach each node
#
# HOW THE CODE WORKS (Simple Explanation):
# 1. User enters nodes, edges, and heuristic values.
# 2. A* begins from the start node.
# 3. For each node, we calculate:
#       g(new) = g(current) + cost
#       f(new) = g(new) + h(neighbor)
# 4. The node with minimum f(n) is always expanded first (priority queue).
# 5. If a better (cheaper) g-value is found, the parent is updated.
# 6. When GOAL is reached, parent[] is used to build the final path.
#
# WHY A* IS USED:
# - A* is both optimal (gives shortest path) and complete (finds path if exists),
#   provided heuristic is admissible.
#
# SAMPLE INPUT:
# Enter number of nodes: 4
# Node names: A B C D
# Number of edges: 4
# A B 1
# B C 3
# A D 7
# C D 1
# Heuristics:
# h(A)=4, h(B)=3, h(C)=1, h(D)=0
# Start: A
# Goal : D
#
# SAMPLE OUTPUT:
# A* Path: A -> B -> C -> D
#
# This is the correct and standard implementation of A* for any graph.
# -------------------------------------------------------------------------
