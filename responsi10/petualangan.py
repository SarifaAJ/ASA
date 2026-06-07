# Nama: Sarifa Nuha Ardanti Jusmar
# NIM: 24060124130082
# Lab: C2

# Knapsack 0/1 dengan DP

n = int(input())
x = int(input())

nilai_harta = []
berat_harta = []

for _ in range(n):
    h, b = map(int, input().split())
    nilai_harta.append(h)
    berat_harta.append(b)

# dp[w] = nilai maksimum dengan kapasitas w
max_harta = [0] * (x + 1)

for i in range(n):
    for w in range(x, berat_harta[i] - 1, -1):
        max_harta[w] = max(max_harta[w], max_harta[w - berat_harta[i]] + nilai_harta[i])

# cari nilai maksimum
max_harga = max(max_harta)

# cari berat minimum yang menghasilkan nilai maksimum
min_berat = 0
for w in range(x + 1):
    if max_harta[w] == max_harga:
        min_berat = w
        break

print(max_harga, min_berat)