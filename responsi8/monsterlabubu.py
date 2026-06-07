# Nama: Sarifa Nuha Ardanti Jusmar
# NIM: 24060124130082
# Lab: C2

N, M = map(int, input().split())
kota = [list(map(int, input().split())) for _ in range(N)]
visited = [[False] * M for _ in range(N)]

#horizontal = [-1, 1, 0, 0]
#vertikal = [0, 0, -1, 1]

gerak = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def dfs(x, y):
    stack = [(x, y)]
    visited[x][y] = True
    count = 0

    while stack:
        cx, cy = stack.pop()
        count += 1

        #for i in range(4):
        #    nx = cx + horizontal[i]
        #    ny = cy + vertikal[i]

        for horizontal, vertikal in gerak:
            nx = cx + horizontal
            ny = cy + vertikal

            if 0 <= nx < N and 0 <= ny < M:
                if not visited[nx][ny] and kota[nx][ny] == 1:
                    visited[nx][ny] = True
                    stack.append((nx, ny))
    return count

area_aman = 0

for i in range(N):
    for j in range(M):
        if kota[i][j] == 1 and not visited[i][j]:
            sel = dfs(i, j)
            if sel >= 2:
                area_aman += 1


print(area_aman)