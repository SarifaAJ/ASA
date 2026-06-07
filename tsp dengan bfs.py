"""
Problem Statement
Seorang salesman ingin mengunjungi semua kota tepat satu kali dan kembali ke kota asal.
Diberikan matriks jarak dist[i][j], carilah biaya perjalanan minimum.

Namun, kali ini Anda harus menyelesaikannya dengan BFS (Breadth-First Search) yang menjelajahi semua kemungkinan rute berdasarkan urutan kunjungan kota.

Constraints:

2 ≤ N ≤ 9 (karena BFS akan memproses N! * N states).

Matriks simetris dengan dist[i][i] = 0.

Input Format

text
N
dist[0][0] dist[0][1] ... dist[0][N-1]
dist[1][0] dist[1][1] ... dist[1][N-1]
...
Output Format
Cetak biaya minimum.
"""


from collections import deque

def tsp_bfs(dist):
    n = len(dist)
    # state: (current_city, visited_mask, current_cost)
    # visited_mask: bit ke-i = 1 jika kota i sudah dikunjungi
    start_city = 0
    start_mask = 1 << start_city
    queue = deque()
    queue.append((start_city, start_mask, 0))
    
    min_cost = float('inf')
    
    while queue:
        city, mask, cost = queue.popleft()
        
        # Jika semua kota sudah dikunjungi
        if mask == (1 << n) - 1:
            # Kembali ke kota awal
            total_cost = cost + dist[city][start_city]
            min_cost = min(min_cost, total_cost)
            continue
        
        # Coba kunjungi semua kota yang belum dikunjungi
        for next_city in range(n):
            if not (mask >> next_city) & 1:  # jika belum dikunjungi
                new_mask = mask | (1 << next_city)
                new_cost = cost + dist[city][next_city]
                queue.append((next_city, new_mask, new_cost))
    
    return min_cost

if __name__ == "__main__":
    n = int(input())
    dist = [list(map(int, input().split())) for _ in range(n)]
    print(tsp_bfs(dist))