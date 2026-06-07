# Nama: Sarifa Nuha Ardanti Jusmar
# NIM: 24060124130082
# Lab: C2

import heapq

INF = 10**18

N = int(input())
jarak = [list(map(int, input().split())) for _ in range(N)]
h = list(map(int, input().split()))
S, T = map(int, input().split())

priority_queue = []
heapq.heappush(priority_queue, (h[S], S))

visited = [False] * N
parent = [-1] * N
found = False


while priority_queue:
    heuristic, pos_sekarang = heapq.heappop(priority_queue)

    if visited[pos_sekarang]:
        continue

    visited[pos_sekarang] = True

    if pos_sekarang == T:
        found = True
        break

    for next_pos in range(N):
        if jarak[pos_sekarang][next_pos] != 0 and not visited[next_pos]:
            heapq.heappush(priority_queue, (h[next_pos], next_pos))
            parent[next_pos] = pos_sekarang


if not found:
    print(-1)
else:
    rute = []
    sekarang = T

    while sekarang != -1:
        rute.append(sekarang)
        sekarang = parent[sekarang]

    rute.reverse()

    print(*rute)