# Nama: Sarifa Nuha Ardanti Jusmar
# NIM: 24060124130082
# Lab: C2

import heapq

INF = 10**18

N = int(input())
jarak = [list(map(int, input().split())) for _ in range(N)]
S, T = map(int, input().split())

dist = [INF] * N
dist[S] = 0

priority_queue = [(0, S)]
visited = {S: (0, None)}

while priority_queue:
    total_dist, pos_sekarang = heapq.heappop(priority_queue)

    if total_dist > dist[pos_sekarang]:
        continue

    if pos_sekarang == T:
        print(total_dist)
        break

    for next_pos in range(N):
        total = jarak[pos_sekarang][next_pos]
        if total != 0:
            total_cost = total_dist + total

            if next_pos not in visited or total_cost < visited[next_pos][0]:
                visited[next_pos] = (total_cost, pos_sekarang)
                dist[next_pos] = total_cost
                heapq.heappush(priority_queue, (total_cost, next_pos))
else:                
    print(-1)
