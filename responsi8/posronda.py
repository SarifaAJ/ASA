# Nama: Sarifa Nuha Ardanti Jusmar
# NIM: 24060124130082
# Lab: C2

def bfs_check(pos_ronda, pos_pertama, laporan, pos):
    visited = set()
    queue = [pos_pertama]
    visited.add(pos_pertama)

    bfs_order = []

    while queue:
        pos_sekarang = queue.pop(0)  
        bfs_order.append(pos_sekarang)

        pos_tetangga = sorted(pos_ronda[pos_sekarang], key=lambda x: pos[x])

        for tetangga in pos_tetangga:
            if tetangga not in visited:
                visited.add(tetangga)
                queue.append(tetangga)

    return bfs_order == laporan


n = int(input())

pos_ronda = [[] for _ in range(n + 1)]

for _ in range(n - 1):
    x, y = map(int, input().split())
    pos_ronda[x].append(y)
    pos_ronda[y].append(x)

laporan = list(map(int, input().split()))

pos = [0] * (n + 1)
for i in range(n):
    pos[laporan[i]] = i

if bfs_check(pos_ronda, 1, laporan, pos):
    print("Ya")
else:
    print("Tidak")