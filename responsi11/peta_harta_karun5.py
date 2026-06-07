# alasan pakai google:
# 1. mencari module di pyhton untuk priority queue 
# (https://www.geeksforgeeks.org/python/heap-queue-or-heapq-in-python/)
# 2. mencari algoritma untuk greedy best first search (GBFS)
# (https://www.geeksforgeeks.org/artificial-intelligence/greedy-best-first-search-in-ai/)

import heapq

N, M = map(int, input().split())

edges = {}
for _ in range(M):
    u, v, w = input().split()
    w = int(w)
    if u not in edges:
        edges[u] = []
    if v not in edges:
        edges[v] = []
    edges[u].append((v, w))
    edges[v].append((u, w))

h = {}
for _ in range(N):
    name, val = input().split()
    h[name] = int(val)

start, goal = input().split()

priority_queue = []
heapq.heappush(priority_queue, (h[start], start))

visited = set()
path = {start: None}

while priority_queue:
    heuristic, current_node = heapq.heappop(priority_queue)

    if current_node in visited:
        continue

    if current_node == goal:
        # Reconstruct path
        result_path = []
        cur = goal
        while cur is not None:
            result_path.append(cur)
            cur = path[cur]
        result_path.reverse()
        
        # Calculate total cost
        total_cost = 0
        for i in range(len(result_path) - 1):
            u = result_path[i]
            v = result_path[i + 1]
            for nxt, w in edges[u]:
                if nxt == v:
                    total_cost += w
                    break
        
        print(*result_path)
        print(total_cost)
        break
    
    visited.add(current_node)
    
    for neighbor, weight in edges.get(current_node, []):
        if neighbor not in visited:
            heapq.heappush(priority_queue, (heuristic[neighbor], neighbor))
            if neighbor not in path:
                path[neighbor] = current_node
else:
    print(-1)

