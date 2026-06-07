# Nama: Sarifa Nuha Ardanti Jusmar
# NIM: 24060124130082
# Lab: C2
 
N, M = map(int, input().split())
peta = [list(map(int, input().split())) for _ in range(N)]
visited = [[False] * M for _ in range(N)]

horizontal = [-1, 1, 0, 0]
vertikal = [0, 0, -1, 1]

def bfs(x, y):
    queue = [(x, y)]
    visited[x][y] = True

    tepi_peta = False

    while queue:
        cx, cy = queue.pop(0)

        if cx == 0 or cx == N - 1 or cy == 0 or cy == M - 1:
            tepi_peta = True

        for i in range(4):
            nx = cx + horizontal[i]
            ny = cy + vertikal[i]

            if 0 <= nx < N and 0 <= ny < M:
                if not visited[nx][ny] and peta[nx][ny] == 0:
                    visited[nx][ny] = True
                    queue.append((nx, ny))
    return tepi_peta


danau = 0
sungai = 0

for i in range(N):
    for j in range(M):
        if peta[i][j] == 0 and not visited[i][j]:
            if bfs(i, j):
                sungai += 1
            else:
                danau += 1

print(danau, sungai)