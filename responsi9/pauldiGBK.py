# Nama: Sarifa Nuha Ardanti Jusmar
# NIM: 24060124130082
# Lab: C2
# Algoritma Dijkstra

import sys

MAX = 1000

N, M = map(int, input().split())
sx, sy, gx, gy = map(int, input().split())

luasGBK = []
for _ in range(N):
    luasGBK.append(list(map(int, input().split())))

dist = [[MAX] * M for _ in range(N)]
visited = [[False] * M for _ in range(N)]

def minDistance():
    minimum = MAX
    x = -1
    y = -1

    for i in range(N):
        for j in range(M):
            if not visited[i][j] and dist[i][j] < minimum:
                minimum = dist[i][j]
                x = i
                y = j
    return x, y

def dijkstra(sx, sy, gx, gy):
    gerak = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    dist[sx][sy] = 0   

    for _ in range(N * M):
        x, y = minDistance()

        if x == -1 and y == -1:
            break

        visited[x][y] = True

        if x == gx and y == gy:
            return dist[x][y]

        for dx, dy in gerak:
            nx = x + dx
            ny = y + dy

            if 0 <= nx < N and 0 <= ny < M:
                if (not visited[nx][ny] and luasGBK[nx][ny] >= 0 and
                        dist[x][y] + luasGBK[nx][ny] < dist[nx][ny]):
                    dist[nx][ny] = dist[x][y] + luasGBK[nx][ny]
    return -1

if luasGBK[sx][sy] < 0 or luasGBK[gx][gy] < 0:
    print(-1)
else:
    print(dijkstra(sx, sy, gx, gy))