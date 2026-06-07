# Nama: Sarifa Nuha Ardanti Jusmar
# NIM: 24060124130082
# Lab: C2

MAX = 10000000

n = int(input())
dist = [list(map(int, input().split())) for _ in range(n)]
visited = [False] * n

def min_out():
    min_val = MAX
    for i in range(n):
        for j in range(n):
            if i != j and dist[i][j] != 0:
                min_val = min(min_val, dist[i][j])
    return min_val if min_val != MAX else 0

def best_cost():
    total = 0
    for i in range(n):
        if not visited[i]:
            total += min_out(i)
    return total

def can_return_to_start(curr):
    return dist[curr][0] != 0

def return_cost(curr):
    return dist[curr][0]
            
def unvisited_nodes():
    return [i for i in range(n) if not visited[i]]
            
def edge_exists(curr, next_node):
    return dist[curr][next_node] != 0 
            
def edge_cost(curr, next_node):
    return dist[curr][next_node] 
 
def dsf_bb(curr, visited_count, cost_so_far):
    lower_bound = cost_so_far + sum(min_out[i] for i in range(n) if not visited[i])

    if lower_bound >= best_cost():
        return best_cost()
    
    if visited_count == n:
        if can_return_to_start(curr):
            total_cost = cost_so_far + return_cost(curr)
            best_cost = min(best_cost, total_cost)
        return best_cost
    
    for next_node in unvisited_nodes():
        if edge_exists(curr, next_node):
            visited[next_node] = True
            dsf_bb(next_node, visited_count+1, cost_so_far + edge_cost)
            visited[next_node] = False
    
visited[0] = True
hasil = dsf_bb(0, 1, 0)

if hasil == MAX:
    print(-1)
else:
    print(hasil)