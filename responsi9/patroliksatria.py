# Nama: Sarifa Nuha Ardanti Jusmar
# NIM: 24060124130082
# Lab: C2
# Algoritma Backtracking

N, M = map(int, input().split())
r, c = map(int, input().split())

gerak = [(-2, 1), (-1, 2), (1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1)]

visited = [[False] * M for _ in range(N)]
wilayah = []

visited[r][c] = True
wilayah.append((r, c))

def patroli_ksatria(path, visited, step, x, y, N, M, gerak):
    if step == N * M:
        return True

    for dx, dy in gerak:
        nx = x + dx
        ny = y + dy

        if 0 <= nx < N and 0 <= ny < M and not visited[nx][ny]:
            visited[nx][ny] = True
            path.append((nx, ny))

            if patroli_ksatria(path, visited, step + 1, nx, ny, N, M, gerak):
                return True

            visited[nx][ny] = False
            path.pop()
    return False

if patroli_ksatria(wilayah, visited, 1, r, c, N, M, gerak):
    for i in range(len(wilayah)):
        print(f"({wilayah[i][0]},{wilayah[i][1]})", end=" ")

        # pindah baris tiap 8 output biar rapi
        if (i + 1) % 8 == 0:
            print()
else:
    print("Ronda Gagal.")
