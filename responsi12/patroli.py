N, M = map(int, input().split())
r, c = map(int, input().split())

gerak = [(r+1, c-1), (r+1, c), (r+1, c+1)]

dp = [[False] * M for _ in range(N)]
ruang = []

dp[r][c] = True
ruang.append((r, c))

def patroli(path, visited, step, x, y, N, M, gerak):
    if step == N * M:
        return True

    for dx, dy in gerak:
        nx = x + dx
        ny = y + dy

        if 0 <= nx < N and 0 <= ny < M and not visited[nx][ny]:
            visited[nx][ny] = True
            path.append((nx, ny))

            if patroli(path, visited, step + 1, nx, ny, N, M, gerak):
                return True

            visited[nx][ny] = False
            path.pop()
    return False

if patroli(ruang, dp, 1, r, c, N, M, gerak):
    for i in range(len(ruang)):
        print(f"({ruang[i][0]},{ruang[i][1]})", end=" ")

        if (i + 1) % 8 == 0:
            print()
else:
    print("Ronda Gagal.")

