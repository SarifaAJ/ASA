import heapq
import time

# =====================================================
# GRAF
# =====================================================

graph = {
    'A': [('B', 7.6), ('J', 11.5)],
    'B': [('C', 3.8)],
    'C': [('D', 2.1)],
    'D': [('E', 3.1)],
    'E': [('F', 2.2), ('H', 1.5)],
    'F': [('G', 1.2)],
    'H': [('I', 2.8)],
    'I': [('G', 2.4)],
    'J': [('K', 12.0)],
    'K': [('L', 4.2)],
    'L': [('G', 2.0)],
    'G': []
}

# =====================================================
# HEURISTIC h(n)
# =====================================================

heuristic = {
    'A': 18.5,
    'B': 11.2,
    'C': 7.5,
    'D': 5.8,
    'E': 3.2,
    'F': 1.1,
    'H': 3.5,
    'I': 2.1,
    'J': 12.5,
    'K': 5.5,
    'L': 1.8,
    'G': 0.0
}

# =====================================================
# RECONSTRUCT PATH
# =====================================================

def reconstruct_path(parent, goal):

    path = []

    current = goal

    while current is not None:
        path.append(current)
        current = parent[current]

    return path[::-1]

# =====================================================
# UCS
# =====================================================

def ucs(start, goal):

    pq = [(0, start)]

    parent = {start: None}
    cost = {start: 0}

    expanded = []

    while pq:

        g, node = heapq.heappop(pq)

        expanded.append(node)

        if node == goal:
            return (
                reconstruct_path(parent, goal),
                g,
                expanded
            )

        for neighbor, weight in graph[node]:

            new_cost = g + weight

            if neighbor not in cost or new_cost < cost[neighbor]:

                cost[neighbor] = new_cost
                parent[neighbor] = node

                heapq.heappush(
                    pq,
                    (new_cost, neighbor)
                )

    return None, float('inf'), expanded

# =====================================================
# GREEDY BEST FIRST SEARCH
# =====================================================

def greedy(start, goal):

    pq = [(heuristic[start], start)]

    parent = {start: None}

    visited = set()

    expanded = []

    while pq:

        h, node = heapq.heappop(pq)

        if node in visited:
            continue

        expanded.append(node)

        if node == goal:

            path = reconstruct_path(parent, goal)

            total_cost = 0

            for i in range(len(path)-1):

                current = path[i]
                next_node = path[i+1]

                for n, w in graph[current]:
                    if n == next_node:
                        total_cost += w

            return path, total_cost, expanded

        visited.add(node)

        for neighbor, weight in graph[node]:

            if neighbor not in visited:

                parent[neighbor] = node

                heapq.heappush(
                    pq,
                    (heuristic[neighbor], neighbor)
                )

    return None, float('inf'), expanded

# =====================================================
# A STAR
# =====================================================

def astar(start, goal):

    pq = [(heuristic[start], 0, start)]

    parent = {start: None}

    g_cost = {start: 0}

    expanded = []

    while pq:

        f, g, node = heapq.heappop(pq)

        expanded.append(node)

        if node == goal:

            return (
                reconstruct_path(parent, goal),
                g,
                expanded
            )

        for neighbor, weight in graph[node]:

            new_g = g + weight

            new_f = new_g + heuristic[neighbor]

            if neighbor not in g_cost or new_g < g_cost[neighbor]:

                g_cost[neighbor] = new_g

                parent[neighbor] = node

                heapq.heappush(
                    pq,
                    (new_f, new_g, neighbor)
                )

    return None, float('inf'), expanded

# =====================================================
# DIJKSTRA
# =====================================================

def dijkstra(start, goal):

    distance = {node: float('inf') for node in graph}

    distance[start] = 0

    parent = {start: None}

    pq = [(0, start)]

    expanded = []

    while pq:

        dist, node = heapq.heappop(pq)

        expanded.append(node)

        if node == goal:
            break

        for neighbor, weight in graph[node]:

            new_dist = dist + weight

            if new_dist < distance[neighbor]:

                distance[neighbor] = new_dist

                parent[neighbor] = node

                heapq.heappush(
                    pq,
                    (new_dist, neighbor)
                )

    return (
        reconstruct_path(parent, goal),
        distance[goal],
        expanded
    )

# =====================================================
# DYNAMIC PROGRAMMING
# =====================================================

memo = {}
expanded_dp = []

def dp_shortest(node, goal):

    expanded_dp.append(node)

    if node == goal:
        return 0, [goal]

    if node in memo:
        return memo[node]

    best_cost = float('inf')
    best_path = []

    for neighbor, weight in graph[node]:

        cost, path = dp_shortest(neighbor, goal)

        total = weight + cost

        if total < best_cost:

            best_cost = total

            best_path = [node] + path

    memo[node] = (best_cost, best_path)

    return memo[node]

# =====================================================
# MAIN PROGRAM
# =====================================================

algorithms = []

# UCS
start_time = time.perf_counter()
path, cost, expanded = ucs('A', 'G')
end_time = time.perf_counter()

algorithms.append((
    "UCS",
    path,
    cost,
    expanded,
    (end_time-start_time)*1000
))

# Greedy
start_time = time.perf_counter()
path, cost, expanded = greedy('A', 'G')
end_time = time.perf_counter()

algorithms.append((
    "Greedy",
    path,
    cost,
    expanded,
    (end_time-start_time)*1000
))

# A*
start_time = time.perf_counter()
path, cost, expanded = astar('A', 'G')
end_time = time.perf_counter()

algorithms.append((
    "A*",
    path,
    cost,
    expanded,
    (end_time-start_time)*1000
))

# Dijkstra
start_time = time.perf_counter()
path, cost, expanded = dijkstra('A', 'G')
end_time = time.perf_counter()

algorithms.append((
    "Dijkstra",
    path,
    cost,
    expanded,
    (end_time-start_time)*1000
))

# Dynamic Programming
memo.clear()
expanded_dp.clear()

start_time = time.perf_counter()

cost, path = dp_shortest('A', 'G')

end_time = time.perf_counter()

algorithms.append((
    "Dynamic Programming",
    path,
    cost,
    expanded_dp,
    (end_time-start_time)*1000
))

# =====================================================
# OUTPUT DETAIL
# =====================================================

for algo, path, cost, expanded, runtime in algorithms:

    print("\n" + "="*40)
    print("ALGORITMA :", algo)
    print("="*40)

    print("Path:")
    print(" -> ".join(path))

    print("\nTotal Cost:")
    print(cost, "km")

    print("\nExpanded Nodes:")
    print(" -> ".join(expanded))

    print("\nJumlah Expanded Nodes:")
    print(len(expanded))

    print("\nRunning Time:")
    print(f"{runtime:.6f} ms")

# =====================================================
# TABEL PERBANDINGAN
# =====================================================

print("\n")
print("="*70)
print("RINGKASAN PERBANDINGAN")
print("="*70)

print(
    f"{'Algoritma':<25}"
    f"{'Cost(km)':<15}"
    f"{'Expanded':<15}"
    f"{'Time(ms)':<15}"
)

for algo, path, cost, expanded, runtime in algorithms:

    print(
        f"{algo:<25}"
        f"{cost:<15.2f}"
        f"{len(expanded):<15}"
        f"{runtime:<15.6f}"
    )